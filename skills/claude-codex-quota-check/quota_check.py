#!/usr/bin/env python3
"""Live Claude + Codex subscription meters on this Mac.

Primary:
  Claude:  claude -p "/usage"
  Codex:   codex app-server JSON-RPC account/rateLimits/read (local login in place)

Fallbacks (labeled stale):
  Claude:  ~/.claude.json cachedUsageUtilization
  Codex:   latest token_count rate_limits in ~/.codex/sessions

Never reads Keychain, ~/.codex/auth.json, or any tokens.
"""
from __future__ import annotations

import fcntl
import json
import os
import pty
import re
import select
import signal
import shutil
import struct
import subprocess
import sys
import termios
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

TZ = ZoneInfo(os.environ.get("QUOTA_TZ", "Asia/Kuala_Lumpur"))
CLIENT = {"name": "quota-check", "title": "Quota Check", "version": "0.1.0"}

# Common macOS install locations, in case the non-login PATH is thin.
for extra in (
    Path.home() / ".local/bin",
    Path("/opt/homebrew/bin"),
    Path("/usr/local/bin"),
):
    s = str(extra)
    if extra.is_dir() and s not in os.environ.get("PATH", ""):
        os.environ["PATH"] = s + os.pathsep + os.environ.get("PATH", "")


def local_ts(value):
    """Convert Unix seconds or ISO-8601 to Asia/Kuala_Lumpur."""
    if value is None or value == "":
        return None
    try:
        if isinstance(value, (int, float)) or (isinstance(value, str) and value.isdigit()):
            dt = datetime.fromtimestamp(int(value), tz=timezone.utc)
        else:
            dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(TZ).strftime("%Y-%m-%d %H:%M %Z")
    except Exception:
        return str(value)


def window_label(minutes):
    return {300: "5-hour", 10080: "weekly"}.get(minutes, f"{minutes}min" if minutes else "unknown")


_MONTHS = {
    "jan": 1, "january": 1, "feb": 2, "february": 2, "mar": 3, "march": 3,
    "apr": 4, "april": 4, "may": 5, "jun": 6, "june": 6, "jul": 7, "july": 7,
    "aug": 8, "august": 8, "sep": 9, "september": 9, "oct": 10, "october": 10,
    "nov": 11, "november": 11, "dec": 12, "december": 12,
}


def parse_claude_reset(raw):
    """Parse /usage reset text: 'Dec 9 at 8am (Asia/Kuala_Lumpur)', 'Nov 26 at 6:10am (...)'
    or a time-only form like '9:10pm (Asia/Kuala_Lumpur)' (next occurrence)."""
    if not raw:
        return None
    raw = raw.strip()
    tzm = re.search(r"\(([^)]+)\)", raw)
    tzname = tzm.group(1) if tzm else None
    try:
        tz = ZoneInfo(tzname) if tzname else TZ
    except Exception:
        tz = TZ
    m = re.search(
        r"(?:(?P<mon>[A-Za-z]{3,9})\.?\s+(?P<day>\d{1,2})(?:,?\s+at)?\s+)?"
        r"(?P<hour>\d{1,2})(?::(?P<minute>\d{2}))?\s*(?P<ampm>am|pm)\b",
        raw,
        re.I,
    )
    if not m:
        return None
    hour = int(m.group("hour"))
    minute = int(m.group("minute") or 0)
    ampm = m.group("ampm").lower()
    if ampm == "pm" and hour < 12:
        hour += 12
    elif ampm == "am" and hour == 12:
        hour = 0
    now = datetime.now(tz)
    try:
        if m.group("mon"):
            mon = _MONTHS.get(m.group("mon").lower())
            if not mon:
                return None
            dt = datetime(now.year, mon, int(m.group("day")), hour, minute, tzinfo=tz)
            if (now - dt).total_seconds() > 86400:
                dt = datetime(now.year + 1, mon, int(m.group("day")), hour, minute, tzinfo=tz)
        else:
            dt = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if dt <= now:
                dt = dt + timedelta(days=1)
    except ValueError:
        return None
    return local_ts(dt.isoformat())


def claude_json_path() -> Path:
    cfg = os.environ.get("CLAUDE_CONFIG_DIR")
    if cfg:
        return Path(cfg).expanduser() / ".claude.json"
    return Path.home() / ".claude.json"


def parse_claude_usage_prose(text: str) -> list[dict]:
    """Parse `/usage` plan-bar lines. Keep raw_reset when the date cannot be converted."""
    windows = []
    # e.g. "Current session: 60% used · resets Aug 10 at 8:59pm (Asia/Seoul)"
    #      "Current week (all models): 96% used · resets Aug 13 at 7:59am (Asia/Kuala_Lumpur)"
    pat = re.compile(
        r"^(Current session|Current week(?: \([^)]+\))?)\s*:\s*"
        r"(\d+(?:\.\d+)?)\s*%\s*used"
        r"(?:\s*[·•\-–]\s*resets?\s+(.+?))?\s*$",
        re.IGNORECASE | re.MULTILINE,
    )
    for m in pat.finditer(text or ""):
        raw_reset = (m.group(3) or "").strip() or None
        windows.append(
            {
                "label": m.group(1).strip(),
                "used_percent": float(m.group(2)),
                "resets_at": parse_claude_reset(raw_reset),
                "resets_raw": raw_reset,
            }
        )
    return windows


class _Screen:
    """Tiny terminal emulator: enough of VT100 to read Claude Code's Ink TUI as text."""

    _CSI = re.compile(r"[0-9;?<>=]*[ -/]*[@-~]")
    _OSC = re.compile(r"\x1b\][^\x07\x1b]*(\x07|\x1b\\)")

    def __init__(self, rows=50, cols=140):
        self.rows, self.cols = rows, cols
        self.g = [[" "] * cols for _ in range(rows)]
        self.r = self.c = 0

    def _nl(self):
        if self.r < self.rows - 1:
            self.r += 1
        else:
            self.g.pop(0)
            self.g.append([" "] * self.cols)

    def feed(self, text):
        i, n = 0, len(text)
        while i < n:
            ch = text[i]
            if ch == "\x1b":
                nxt = text[i + 1] if i + 1 < n else ""
                if nxt == "[":
                    m = self._CSI.match(text, i + 2)
                    if not m:
                        i += 2
                        continue
                    seq = m.group(0)
                    i = m.end()
                    self._csi(seq)
                    continue
                if nxt == "]":
                    m = self._OSC.match(text, i)
                    i = m.end() if m else i + 2
                    continue
                i += 2
                continue
            if ch == "\r":
                self.c = 0
            elif ch == "\n":
                self._nl()
            elif ch == "\b":
                self.c = max(0, self.c - 1)
            elif ch == "\t":
                self.c = min(self.cols - 1, (self.c // 8 + 1) * 8)
            elif ord(ch) >= 32:
                if self.c >= self.cols:
                    self.c = 0
                    self._nl()
                self.g[self.r][self.c] = ch
                self.c += 1
            i += 1

    def _csi(self, seq):
        fin = seq[-1]
        par = seq[:-1]
        if par[:1] in "?<>=" and par:
            return  # private modes (cursor visibility, kitty keyboard, ...)
        nums = [int(x) if x.isdigit() else 0 for x in par.split(";")] if par else []

        def a(k, d=1):
            return nums[k] if len(nums) > k and nums[k] else d

        if fin in "Hf":
            self.r, self.c = min(a(0) - 1, self.rows - 1), min(a(1) - 1, self.cols - 1)
        elif fin == "A":
            self.r = max(0, self.r - a(0))
        elif fin == "B":
            self.r = min(self.rows - 1, self.r + a(0))
        elif fin == "C":
            self.c = min(self.cols - 1, self.c + a(0))
        elif fin == "D":
            self.c = max(0, self.c - a(0))
        elif fin == "G":
            self.c = min(a(0) - 1, self.cols - 1)
        elif fin == "d":
            self.r = min(a(0) - 1, self.rows - 1)
        elif fin == "K":
            m0 = nums[0] if nums else 0
            if m0 == 0:
                self.g[self.r][self.c:] = [" "] * (self.cols - self.c)
            elif m0 == 1:
                self.g[self.r][: self.c + 1] = [" "] * (self.c + 1)
            else:
                self.g[self.r] = [" "] * self.cols
        elif fin == "J":
            m0 = nums[0] if nums else 0
            if m0 in (2, 3):
                self.g = [[" "] * self.cols for _ in range(self.rows)]
            elif m0 == 0:
                self.g[self.r][self.c:] = [" "] * (self.cols - self.c)
                for rr in range(self.r + 1, self.rows):
                    self.g[rr] = [" "] * self.cols
        elif fin == "X":
            k = a(0)
            self.g[self.r][self.c:self.c + k] = [" "] * min(k, self.cols - self.c)

    def text(self):
        return "\n".join("".join(r).rstrip() for r in self.g).rstrip()


def parse_claude_usage_screen(text: str) -> list[dict]:
    """Parse the interactive /usage 'Usage' tab:
        Current session
        ███████   46% used
        Resets 9:10pm (Asia/Kuala_Lumpur)
    Same for 'Current week (all models)' and scoped weekly lines."""
    lines = (text or "").splitlines()
    windows = []
    for idx, line in enumerate(lines):
        h = re.match(r"^\s*(Current session|Current week(?: \([^)]+\))?)\s*$", line, re.I)
        if not h:
            continue
        used, raw_reset = None, None
        for nxt in lines[idx + 1: idx + 5]:
            if re.match(r"^\s*Current (session|week)", nxt, re.I):
                break
            mu = re.search(r"(\d+(?:\.\d+)?)\s*%\s*used", nxt, re.I)
            if mu and used is None:
                used = float(mu.group(1))
            mr = re.match(r"^\s*Resets?\s+(.+?)\s*$", nxt, re.I)
            if mr and raw_reset is None:
                raw_reset = mr.group(1)
        if used is None:
            continue
        windows.append(
            {
                "label": h.group(1).strip(),
                "used_percent": used,
                "resets_at": parse_claude_reset(raw_reset),
                "resets_raw": raw_reset,
            }
        )
    return windows


def _claude_pty_cwd() -> str:
    """Dedicated empty folder so interactive sessions never land in a real project."""
    d = os.environ.get("QUOTA_CLAUDE_CWD") or str(Path.home() / ".cache" / "quota-check")
    os.makedirs(d, exist_ok=True)
    return d


def read_claude_pty(total_timeout=45.0):
    """Open interactive `claude` in a pseudo-terminal, run the local /usage command, parse the
    plan bars off the screen, then exit. Sends no model prompt. Always kills its process group."""
    claude = shutil.which("claude")
    if not claude:
        return {"ok": False, "error": "claude CLI not on PATH"}
    cwd = _claude_pty_cwd()
    env = dict(os.environ, TERM="xterm-256color", DISABLE_AUTOUPDATER="1")
    deadline = time.time() + total_timeout
    try:
        pid, fd = pty.fork()
    except Exception as e:
        return {"ok": False, "error": f"pty fork failed: {e}"}
    if pid == 0:  # child: own session/process group via forkpty
        try:
            os.chdir(cwd)
            os.execve(claude, [claude], env)
        finally:
            os._exit(127)
    scr = _Screen(50, 140)
    state = {"alive": True}

    def pump(t):
        end = min(time.time() + t, deadline)
        while time.time() < end and state["alive"]:
            r, _, _ = select.select([fd], [], [], 0.2)
            if r:
                try:
                    d = os.read(fd, 65536)
                except OSError:
                    state["alive"] = False
                    return
                if not d:
                    state["alive"] = False
                    return
                scr.feed(d.decode("utf8", "replace"))

    def send(b):
        if state["alive"]:
            try:
                os.write(fd, b)
            except OSError:
                state["alive"] = False

    result = {"ok": False, "error": "interactive /usage did not show plan bars"}
    try:
        fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 50, 140, 0, 0))
        # 1. wait for the prompt (accept the one-time folder-trust dialog for our own empty folder)
        ready = False
        trusted = False
        while time.time() < deadline and state["alive"] and not ready:
            pump(0.5)
            t = scr.text()
            if "trust this folder" in t and not trusted:
                sel = next((l for l in t.splitlines() if "❯" in l), "")
                if "Yes, I trust" in sel:
                    send(b"\r")
                    trusted = True
                else:
                    send(b"\x1b[B")
                    pump(0.4)
            elif re.search(r"^\s*❯", t, re.M) and "trust this folder" not in t and "Claude Code v" in t:
                ready = True
        if not ready:
            result["error"] = "claude did not reach its prompt"
            return result
        pump(0.5)
        # 2. run /usage (local command; no model call)
        send(b"/usage")
        pump(1.0)
        send(b"\r")
        windows = []
        while time.time() < deadline and state["alive"]:
            pump(0.7)
            windows = parse_claude_usage_screen(scr.text())
            if any(w["label"].lower().startswith("current week") for w in windows) and \
               any(w["label"].lower() == "current session" for w in windows):
                pump(0.5)
                windows = parse_claude_usage_screen(scr.text())
                break
        screen = scr.text()
        if windows:
            result = {
                "ok": True,
                "exit_code": 0,
                "windows": windows,
                "raw_text": screen,
                "stale_note": None,
                "error": None,
            }
            if re.search(r"last-known usage|could not refresh", screen, re.I):
                result["stale_note"] = "CLI reported last-known data"
        else:
            result["raw_text"] = screen[-1500:]
        send(b"\x1b")
        pump(0.4)
        send(b"/exit\r")
        pump(1.0)
        return result
    except Exception as e:  # never let the helper crash the feed
        return {"ok": False, "error": f"pty error: {e}"}
    finally:
        for sig in (signal.SIGTERM, signal.SIGKILL):
            try:
                os.killpg(pid, sig)  # pid is our own session leader (forkpty)
            except Exception:
                pass
            if sig == signal.SIGTERM:
                time.sleep(0.4)
        try:
            os.close(fd)
        except Exception:
            pass
        try:
            os.waitpid(pid, 0)
        except Exception:
            pass


def read_claude_live():
    """Interactive /usage (pty) first - Claude Code >= 2.1.326 no longer prints plan bars with
    `claude -p "/usage"`. Fall back to the old `-p` text for older CLIs."""
    via_pty = read_claude_pty()
    if via_pty.get("ok") and via_pty.get("windows"):
        via_pty["method"] = 'interactive claude /usage (pty)'
        return via_pty
    legacy = _read_claude_print()
    if legacy.get("windows"):
        return legacy
    legacy["pty_error"] = via_pty.get("error")
    return legacy


def _read_claude_print():
    claude = shutil.which("claude")
    if not claude:
        return {"ok": False, "error": "claude CLI not on PATH"}
    try:
        r = subprocess.run(
            [claude, "-p", "/usage"],
            capture_output=True,
            text=True,
            timeout=45,
        )
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "claude -p /usage timed out"}
    except Exception as e:
        return {"ok": False, "error": str(e)}
    text = (r.stdout or "").strip() or (r.stderr or "").strip()
    stale_note = None
    if re.search(r"last-known usage|could not refresh|rate limited", text, re.I):
        stale_note = "CLI reported last-known or rate-limited data"
    windows = parse_claude_usage_prose(text)
    return {
        "ok": r.returncode == 0 and bool(windows or text),
        "exit_code": r.returncode,
        "windows": windows,
        "raw_text": text,
        "stale_note": stale_note,
        "error": None if r.returncode == 0 else (r.stderr or text or f"exit {r.returncode}"),
    }


def read_claude_cache():
    p = claude_json_path()
    if not p.is_file():
        return {"ok": False, "error": f"missing {p}"}
    try:
        data = json.loads(p.read_text())
    except Exception as e:
        return {"ok": False, "error": f"could not parse {p}: {e}"}
    c = data.get("cachedUsageUtilization") or {}
    util = c.get("utilization") or {}
    fetched = c.get("fetchedAtMs")
    age_min = int((time.time() * 1000 - fetched) / 60000) if fetched else None
    windows = []
    for key, label in (("five_hour", "5-hour session"), ("seven_day", "weekly all models")):
        w = util.get(key) or {}
        if "utilization" in w:
            windows.append(
                {
                    "label": label,
                    "used_percent": w.get("utilization"),
                    "resets_at": local_ts(w.get("resets_at")),
                }
            )
    for item in util.get("limits") or []:
        kind = item.get("kind")
        if kind in ("session", "weekly_all"):
            continue  # already covered by five_hour / seven_day
        windows.append(
            {
                "label": f"weekly scoped ({kind})",
                "used_percent": item.get("percent"),
                "resets_at": local_ts(item.get("resets_at")),
            }
        )
    return {
        "ok": bool(windows),
        "source": str(p),
        "age_minutes": age_min,
        "windows": windows,
        "error": None if windows else "cachedUsageUtilization missing or empty",
    }


def _rpc_wait(proc, req_id, timeout):
    deadline = time.time() + timeout
    while time.time() < deadline:
        remaining = deadline - time.time()
        if remaining <= 0:
            break
        line = proc.stdout.readline()
        if not line:
            stderr = ""
            if proc.stderr:
                try:
                    stderr = proc.stderr.read() or ""
                except Exception:
                    pass
            raise RuntimeError(
                f"app-server stdout closed before id={req_id}"
                + (f"; stderr={stderr.strip()[:500]}" if stderr.strip() else "")
            )
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        if msg.get("id") == req_id:
            return msg
    raise TimeoutError(f"timed out waiting for app-server response id={req_id}")


def windows_from_snapshot(snap: dict) -> list[dict]:
    out = []
    if not snap:
        return out
    for slot in ("primary", "secondary"):
        w = snap.get(slot)
        if not w:
            continue
        mins = w.get("windowDurationMins", w.get("window_minutes"))
        used = w.get("usedPercent", w.get("used_percent"))
        resets = w.get("resetsAt", w.get("resets_at"))
        if used is None and mins is None:
            continue
        out.append(
            {
                "label": window_label(mins),
                "used_percent": used,
                "resets_at": local_ts(resets),
                "window_minutes": mins,
            }
        )
    return out


def read_codex_live():
    codex = shutil.which("codex")
    if not codex:
        return {"ok": False, "error": "codex CLI not on PATH"}
    proc = None
    try:
        proc = subprocess.Popen(
            [codex, "app-server"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
        )

        def send(msg):
            proc.stdin.write(json.dumps(msg) + "\n")
            proc.stdin.flush()

        send({"id": 1, "method": "initialize", "params": {"clientInfo": CLIENT}})
        init = _rpc_wait(proc, 1, 20)
        if "error" in init:
            return {"ok": False, "error": f"initialize failed: {init['error']}"}
        send({"method": "initialized", "params": {}})
        send({"id": 2, "method": "account/rateLimits/read"})
        resp = _rpc_wait(proc, 2, 30)
        if "error" in resp:
            return {"ok": False, "error": resp["error"]}
        result = resp.get("result") or {}
        snap = result.get("rateLimits") or result.get("rate_limits") or {}
        windows = windows_from_snapshot(snap)
        extra = []
        by_id = result.get("rateLimitsByLimitId") or result.get("rate_limits_by_limit_id") or {}
        main_id = snap.get("limitId") or snap.get("limit_id")
        for lid, other in by_id.items():
            if lid == main_id:
                continue
            ow = windows_from_snapshot(other or {})
            if ow:
                extra.append(
                    {
                        "limit_id": lid,
                        "limit_name": (other or {}).get("limitName") or (other or {}).get("limit_name"),
                        "windows": ow,
                    }
                )
        credits = snap.get("credits") or {}
        reset_credits = result.get("rateLimitResetCredits") or result.get("rate_limit_reset_credits") or {}
        return {
            "ok": True,
            "plan_type": snap.get("planType") or snap.get("plan_type"),
            "limit_id": main_id,
            "limit_name": snap.get("limitName") or snap.get("limit_name"),
            "ordinary_usage_allowed": result.get("ordinaryUsageAllowed", result.get("ordinary_usage_allowed")),
            "limit_reached": snap.get("rateLimitReachedType") or snap.get("rate_limit_reached_type"),
            "credits": {
                "has_credits": credits.get("hasCredits", credits.get("has_credits")),
                "unlimited": credits.get("unlimited"),
                "balance": credits.get("balance"),
            }
            if credits
            else None,
            "reset_credits_available": reset_credits.get("availableCount", reset_credits.get("available_count")),
            "windows": windows,
            "other_limit_buckets": extra or None,
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}
    finally:
        if proc is not None:
            try:
                if proc.stdin:
                    proc.stdin.close()
            except Exception:
                pass
            try:
                proc.kill()
                proc.wait(timeout=5)
            except Exception:
                pass


def read_codex_sessions():
    root = Path(os.environ.get("CODEX_HOME") or (Path.home() / ".codex")) / "sessions"
    if not root.is_dir():
        return {"ok": False, "error": f"missing {root}"}
    files = sorted(root.rglob("rollout-*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        files = sorted(root.rglob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)
    for f in files[:40]:
        try:
            lines = f.read_text(errors="replace").splitlines()
        except Exception:
            continue
        for line in reversed(lines):
            if "token_count" not in line or "rate_limits" not in line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            payload = rec.get("payload") or rec
            if payload.get("type") != "token_count":
                continue
            rl = payload.get("rate_limits") or {}
            # Normalize snake_case snapshot into the same window helper
            snap = {
                "primary": rl.get("primary"),
                "secondary": rl.get("secondary"),
            }
            windows = windows_from_snapshot(snap)
            if not windows:
                continue
            return {
                "ok": True,
                "source": str(f),
                "snapshot_time": rec.get("timestamp"),
                "plan_type": rl.get("plan_type") or rl.get("planType"),
                "limit_id": rl.get("limit_id") or rl.get("limitId"),
                "limit_reached": rl.get("rate_limit_reached_type") or rl.get("rateLimitReachedType"),
                "windows": windows,
            }
    return {"ok": False, "error": "no rate_limits snapshot with windows in recent sessions"}


def build_report():
    claude_live = read_claude_live()
    claude_cache = read_claude_cache()
    if claude_live.get("ok") and claude_live.get("windows") and not claude_live.get("stale_note"):
        claude = {"source": "live", "method": claude_live.get("method") or 'claude -p "/usage"', **{k: claude_live[k] for k in ("windows", "raw_text") if k in claude_live}}
    elif claude_live.get("ok") and claude_live.get("windows") and claude_live.get("stale_note"):
        claude = {
            "source": "stale",
            "method": 'claude -p "/usage" (CLI said last-known / rate-limited)',
            "note": claude_live.get("stale_note"),
            "windows": claude_live.get("windows"),
            "raw_text": claude_live.get("raw_text"),
        }
    elif claude_cache.get("ok"):
        claude = {
            "source": "stale",
            "method": "cachedUsageUtilization in ~/.claude.json",
            "note": f"cache age {claude_cache.get('age_minutes')} minutes; live /usage failed: {claude_live.get('error')}",
            "windows": claude_cache.get("windows"),
            "live_error": claude_live.get("error"),
            "live_raw_text": claude_live.get("raw_text"),
        }
    else:
        claude = {
            "source": "unavailable",
            "live_error": claude_live.get("error"),
            "cache_error": claude_cache.get("error"),
            "live_raw_text": claude_live.get("raw_text"),
        }

    codex_live = read_codex_live()
    if codex_live.get("ok") and codex_live.get("windows") is not None:
        # empty windows can still be a valid live response (e.g. unexpected shape)
        payload = {k: v for k, v in codex_live.items() if k not in ("ok",)}
        if codex_live.get("windows"):
            codex = {"source": "live", "method": "codex app-server account/rateLimits/read", **payload}
        else:
            # Live call succeeded but no windows — try fallback, keep live metadata
            fallback = read_codex_sessions()
            if fallback.get("ok"):
                codex = {
                    "source": "stale",
                    "method": "session JSONL (live returned no windows)",
                    "live_meta": payload,
                    **{k: fallback[k] for k in fallback if k != "ok"},
                }
            else:
                codex = {"source": "live", "method": "codex app-server account/rateLimits/read", "note": "live call ok but no windows", **payload}
    else:
        fallback = read_codex_sessions()
        if fallback.get("ok"):
            codex = {
                "source": "stale",
                "method": "session JSONL token_count rate_limits",
                "note": f"live app-server failed: {codex_live.get('error')}",
                "live_error": codex_live.get("error"),
                **{k: fallback[k] for k in fallback if k != "ok"},
            }
        else:
            codex = {
                "source": "unavailable",
                "live_error": codex_live.get("error"),
                "fallback_error": fallback.get("error"),
            }

    return {
        "generated_at": datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S %Z"),
        "paths": {
            "HOME": str(Path.home()),
            "CLAUDE_CONFIG_DIR": os.environ.get("CLAUDE_CONFIG_DIR"),
            "CODEX_HOME": os.environ.get("CODEX_HOME"),
            "claude_json": str(claude_json_path()),
            "claude_cli": shutil.which("claude"),
            "codex_cli": shutil.which("codex"),
            "python3": sys.executable,
        },
        "claude": claude,
        "codex": codex,
    }


if __name__ == "__main__":
    json.dump(build_report(), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
