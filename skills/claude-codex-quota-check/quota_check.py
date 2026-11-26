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

import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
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
    """Parse '/usage' reset text like 'Nov 26 at 6:10am (Asia/Kuala_Lumpur)'."""
    if not raw:
        return None
    m = re.search(
        r"(?P<mon>[A-Za-z]{3,9})\s+(?P<day>\d{1,2})\s+at\s+"
        r"(?P<hour>\d{1,2})(?::(?P<minute>\d{2}))?\s*(?P<ampm>am|pm)?"
        r"(?:\s*\((?P<tz>[^)]+)\))?",
        raw,
        re.I,
    )
    if not m:
        return None
    mon = _MONTHS.get(m.group("mon").lower())
    if not mon:
        return None
    hour = int(m.group("hour"))
    minute = int(m.group("minute") or 0)
    ampm = (m.group("ampm") or "").lower()
    if ampm == "pm" and hour < 12:
        hour += 12
    elif ampm == "am" and hour == 12:
        hour = 0
    tzname = m.group("tz") or "Asia/Kuala_Lumpur"
    try:
        tz = ZoneInfo(tzname)
    except Exception:
        tz = TZ
    now = datetime.now(tz)
    try:
        dt = datetime(now.year, mon, int(m.group("day")), hour, minute, tzinfo=tz)
    except ValueError:
        return None
    if (now - dt).total_seconds() > 86400:
        dt = datetime(now.year + 1, mon, int(m.group("day")), hour, minute, tzinfo=tz)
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


def read_claude_live():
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
        claude = {"source": "live", "method": 'claude -p "/usage"', **{k: claude_live[k] for k in ("windows", "raw_text") if k in claude_live}}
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
