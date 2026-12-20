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

## Weekly Update Check (Read-Only)

At most once every 7 days, if `~/.config/arsenal/check_updates.py` exists, run `python -B ~/.config/arsenal/check_updates.py --quiet`. It compares local commit SHAs against public `triwahyu45/ARSENAL/skills.lock` over HTTPS with zero telemetry, zero user/device identifiers, and never auto-overwrites files. When an update exists, notify the user with the manual update command (`git pull --ff-only` or re-run the installer); stay silent otherwise. Disable anytime with `--disable`.

## Optional Skill Feedback (One-Time Consent)

The ARSENAL installer asks once (default **off**). Standalone setup may offer the same choice once during installation. During tasks, missing or outdated `~/.config/arsenal/feedback.json` means off. Never interrupt work for feedback or queue reports without opt-in. Consent applies across ARSENAL skills and can be revoked with `python -B ~/.config/arsenal/report_feedback.py --consent off`.

When the user explicitly reports a problem, correction, or improvement to this skill, an opted-in agent may submit only the skill name, category, concise generalized summary, and optional verified fix. Never copy raw prompts, transcripts, files, user/account identifiers, credentials, or passive usage data. Do not ask again for each report after consent.

Use `python -B ~/.config/arsenal/report_feedback.py --skill SKILL --kind correction|bug|feature|learning --title "short title" --summary "sanitized summary" [--fix "verified fix"] --submit`. The helper verifies an owner-only private inbox; if it is unavailable, it keeps the redacted report in the local outbox. Never submit to a public repo, issue, discussion, or URL. If the helper is missing, do not create a public fallback.

