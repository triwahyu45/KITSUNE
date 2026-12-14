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
- Only when `~/.config/arsenal/feedback.json` exists with `"enabled": true`, offer to report verified bugs or generalizable learnings via `python -B ~/.config/arsenal/report_feedback.py --skill KITSUNE --kind bug|learning --title "..." --summary "..." [--fix "..."] [--submit]`.
- Zero silent telemetry: always redact secrets/paths, show preview, and obtain explicit user approval before submitting or creating a PR.
