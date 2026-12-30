---
name: kitsune
description: Social & Instagram Ops playbook combining Meta official Instagram Messaging API webhooks with cautious manual-assist Android ADB workflows, profile /100 audits, and rate-limit safety gates. Use when designing Instagram DM/story/profile ops. Do NOT use for writing copy or Voice DNA (use scribe).
license: MIT
compatibility: Meta Instagram Messaging API (default) or Windows + ADB/MuMu Player 12 (manual assist)
---

# Kitsune — Social & Instagram Ops Playbook

Executes **compliant Instagram DM/funnel operations** — defaulting to the **official Meta Instagram Messaging API**, with cautious manual-assist Android ADB workflows as fallback — paired with human-sounding copywriting from **`scribe`**.

---

## Core Workflow
- **Golden Starter**: [`templates/ig_webhook_reply.py`](templates/ig_webhook_reply.py) (official Meta webhook HMAC + reply starter).

1. **Copywriting & Voice DNA**: Delegate hook, storytelling, Dumbify, and Anti-AI/Voice DNA passes to **`scribe`** (Single Source of Truth).
2. **Default Production Path — Official Meta Messaging API** ([`references/meta-official-api.md`](references/meta-official-api.md)):
   - Professional account + verified webhook (`X-Hub-Signature-256`), 24h window compliance, bot disclosure, and human escalation path.
3. **Manual-Assist Fallback — Android Emulator Ops** ([`references/mumu-android-ops.md`](references/mumu-android-ops.md)):
   - **Risk Gate**: Manual-assist only — enforce strict rate limits, **zero cold mass-DM**, no unapproved auto-posting, and UI bounds checks against accidental audio/video calls.
4. **Instagram Growth & Funnel Ops** ([`references/ig-engagement-and-ops.md`](references/ig-engagement-and-ops.md)):
   - 12-part profile audit (`/100`), Story-to-DM sticker funnels, and human comment/reply triage.

---

## Top Pitfalls

- **Cold mass-DM / unapproved auto-posting:** Violates Meta policy and risks account restriction.
- **Skipping `X-Hub-Signature-256` verification:** Always validate webhook signatures on raw bytes.
- **Writing generic AI captions inside `kitsune`:** Delegate voice and anti-slop polish to `scribe`.
- **Unchecked emulator taps:** Verify screen bounds with `d.screenshot()` to avoid accidental calls.

## Example Prompt → Output

- *Prompt:* "Audit my IG profile JSON and draft a compliant Story-to-DM webhook reply."
- *Output:* `python -B scripts/ig_profile_lint.py profile.json --strict --json` score + patched `ig_webhook_reply.py` handler with signature check and 24h window guard.

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before delivering copy or completing emulator actions:
1. Audit every draft against `SCRIBE` (`Voice DNA` + 6 AI-slop tells); read aloud to verify natural Indonesian/English cadence.
2. After MuMu Android actions, inspect `d.screenshot()` to confirm the exact target screen/message state and zero accidental calls.
3. Check profile and caption limits offline with [ig_profile_lint.py](scripts/ig_profile_lint.py): `python -B scripts/ig_profile_lint.py profile.json --strict --json`.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. channel mode (`official API / manual-assist ADB`), goal (`audit / DM / story`), and rate-limit tier) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: KITSUNE` (or `Skill: KITSUNE (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code Projects)
- Auto `git init` + binary-safe `.gitignore` (ADB screenshots, cookies/sessions, `.env*`, tokens) if missing, and create structured `git commit` (`feat:`/`fix:`/`chore:`) after every verified webhook/script/audit iteration.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill KITSUNE --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).