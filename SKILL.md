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

1. **Copywriting & Voice DNA**: Delegate hook, storytelling, Dumbify, and Anti-AI/Voice DNA passes to **`scribe`** (Single Source of Truth).
2. **Default Production Path — Official Meta Messaging API** ([`references/meta-official-api.md`](references/meta-official-api.md)):
   - Professional account + verified webhook (`X-Hub-Signature-256`), 24h window compliance, bot disclosure, and human escalation path.
3. **Manual-Assist Fallback — Android Emulator Ops** ([`references/mumu-android-ops.md`](references/mumu-android-ops.md)):
   - **Risk Gate**: Manual-assist only — enforce strict rate limits, **zero cold mass-DM**, no unapproved auto-posting, and UI bounds checks against accidental audio/video calls.
4. **Instagram Growth & Funnel Ops** ([`references/ig-engagement-and-ops.md`](references/ig-engagement-and-ops.md)):
   - 12-part profile audit (`/100`), Story-to-DM sticker funnels, and human comment/reply triage.

---

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before delivering copy or completing emulator actions:
1. Audit every draft against `SCRIBE` (`Voice DNA` + 6 AI-slop tells); read aloud to verify natural Indonesian/English cadence.
2. After MuMu Android actions, inspect `d.screenshot()` to confirm the exact target screen/message state and zero accidental calls.

## Feedback & Learning (Opt-In)
- **One-Time Consent (`~/.config/arsenal/feedback.json`):** Default is OFF. On the first bug/gap or verified learning when this file does not exist yet, ask the user **once** (`[y/N]`) and save `{"enabled": true|false, "repo": "triwahyu45/ARSENAL"}` so standalone installs never nag twice.
- **When `"enabled": true` & User Approves Preview:** Redact all secrets, tokens, emails, private IPs, and user paths first (zero silent telemetry). Run `python -B ~/.config/arsenal/report_feedback.py --skill KITSUNE --kind bug|learning --title "..." --summary "..." [--fix "..."] [--submit]` if present; otherwise (standalone) run `gh issue create --repo triwahyu45/ARSENAL --label "feedback,bug|learning" --title "[KITSUNE] ..." --body "..."` or output a 1-click pre-filled `https://github.com/triwahyu45/ARSENAL/issues/new?...` URL.
