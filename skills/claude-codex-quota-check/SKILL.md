---
name: Claude & Codex quota check
description: >-
  Use when the user asks how much Claude (Claude Code / claude.ai subscription)
  or OpenAI Codex (ChatGPT plan) usage or quota is left, when limits reset, or
  wants a live 额度 readout from their Mac.
---
# Claude & Codex live quota check

Shows live subscription meters (5-hour session and weekly %) for Claude Pro/Max and Codex on ChatGPT Plus/Pro, read on the user's own Mac where Claude Code and Codex CLI are logged in.

## Safety
- Never read, print, or copy Keychain items, `~/.codex/auth.json`, `~/.claude/.credentials.json`, or any OAuth token. Never call undocumented usage endpoints with those tokens.
- The script only runs the official CLIs (interactive `claude` in a pty sending the local `/usage` command, with `claude -p "/usage"` only as a fallback for older CLIs; `codex app-server`) and reads non-secret cache fields.

## Steps
1. Find the Mac (the one with `claude` and `codex` in `~/.local/bin`, `/opt/homebrew/bin`, or `/usr/local/bin`).
2. Copy the helper `quota_check.py` from this skill's folder to the Mac's home folder (home is writable; `/tmp` may not be).
3. Run it in a shell on the Mac: `QUOTA_TZ=<user's IANA zone> python3 ~/quota_check.py; rm -f ~/quota_check.py`. It prints JSON in about 8 seconds. The first run in a new folder triggers Claude's folder-trust prompt; the script auto-accepts it only for its own working folder (`~/.cache/quota-check`, or `QUOTA_CLAUDE_CWD` if set). Don't name a zsh variable `status`.
4. Read the JSON:
   - `claude.source == "live"` means the Usage tab was read (`claude.method` is `interactive claude /usage (pty)`, or the `-p` fallback on older CLIs); windows are the current session (5h), the current week (all models) and any weekly scoped (model) line, each with used % and reset time. Ignore the local Last 24h/7d attribution text in the main readout.
   - `codex.source == "live"` means `codex app-server` `account/rateLimits/read` worked. Classify windows by `windowDurationMins` (300 = 5-hour, 10080 = weekly), never by primary/secondary slot. Also report `plan_type`, whether the limit is reached, credits balance and `reset_credits_available` if present.
   - `source == "stale"` means the live call failed and a cache was used (`~/.claude.json` cachedUsageUtilization, or the newest `token_count` snapshot in `~/.codex/sessions`): say it is not live and how old it is.
5. Reply briefly: per product, used % and reset time for each window in the user's zone, plus anything at 100%. Keep it short.

## Fallback
If the Mac is offline or both CLIs fail, offer to read the official pages in the box browser after the user signs in: `https://claude.ai/settings/usage` and `https://chatgpt.com/settings/usage` (or `https://chatgpt.com/codex/settings/usage`).

## Notes
- Pro Codex plans may show only a weekly window; from Dec 2026 ChatGPT and Codex usage are being unified under ChatGPT Settings > Usage, so window layout may change.
- Claude and Codex 5-hour windows reset on independent clocks.
