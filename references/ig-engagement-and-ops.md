# Instagram Profile, Story-to-DM & Engagement Operations

> Sub-module for `KITSUNE` covering profile optimization, Story conversion arcs, DM outreach, and human comment/reply triage (paired with `mumu-android-ops.md`).

---

## 1. 12-Part Instagram Profile Audit (`/100`)

Before driving traffic with Reels or outreach, verify every conversion lever on the profile:
1. **Searchable Name Field**: Include niche/outcome keyword next to brand/name (not duplicate handle).
2. **Bio Clarity (3 Lines Max)**: Who you help + concrete outcome -> Proof/credibility -> Single unambiguous CTA.
3. **Single Focused Link**: One primary destination cleanly labeled (avoid bloated link trees with 10 competing buttons).
4. **Highlights & Pinned Three**: Curate 3–4 Highlights (Start Here, Proof/Results, Behind the Scenes, Offer) and pin top 3 posts (Credibility/Origin, Best Value/Reach, Direct Conversion/CTA).
5. **Grid Visual Coherence**: Clean cover typography and instant readability in 3-column mobile view.

---

## 2. Daily Story Sequence & Sticker Funnels

Run 3–5 frame Story arcs instead of random one-off reposts:
- **Frame 1 (Context / Curiosity)**: Visual behind-the-scenes, unfinished build, or contrarian observation (low friction **Poll** or **Emoji Slider** to warm algorithm signals).
- **Frame 2–3 (Proof / Mini-Case)**: Real screen recording, before/after, or problem breakdown.
- **Frame 4 (DM Trigger)**: **Question box** or clear keyword DM sticker moving warm viewers directly into DMs without feeling pushy.

---

## 3. DM Outreach & Reply Triage

- **DM Execution**:
  - **Keyword Delivery**: Deliver promised asset in message 1, then ask 1 qualifying context question.
  - **Warm Engager / Collab Pitch**: Reference something specific they posted/did in Line 1; state clear mutual upside; max 2 polite follow-ups spaced naturally.
- **Comment & Reply Triage**:
  - **Inbound Comments on Own Posts**: Prioritize leads/questions > thoughtful peers > constructive critics; convert high-intent commenters to DM naturally without spammy links.
  - **Outbound Engagement Comments**: Write specific, opinionated 1–2 sentence reactions to the post's core point — never generic *"Great post! 🔥"* bot filler.

---

## 4. Headless Multi-Platform Upload & Meta Threads Ops (Playwright)

- **Headless-First Default:** Run Playwright uploads (`TikTok`, `IG Reels`, `Threads`) **headless** by default so no Chrome window interrupts the user. Only ask before switching to `--headed` for platforms that explicitly reject headless login fingerprints (e.g., Google/YouTube Studio `blocked_login`).
- **Meta Threads Composer & Live Verification (`threads.com`):**
  - Open the composer with `page.get_by_text("New thread", exact=False).first` or `page.get_by_text("What's new?", exact=False).first` (Threads renders the pill/prompt as non-button elements — strict `button:has-text(...)` misses it).
  - Attach MP4 via `input[type="file"]` inside `div[role="dialog"]`, insert UTF-8 caption with `keyboard.insert_text` (`--caption-file` on Windows PowerShell 5.1 to preserve quotes/emojis), wait for `<video>` preview before clicking `Post`.
  - **Never treat a spinning `"Posting..."` toast as confirmed live:** Navigate headlessly to `https://www.threads.com/@<handle>` and verify the caption text appears on the profile before reporting `LIVE`.
- **Clean Short-Form Caption Format:** Always confirm caption before publishing. Preserve the user's exact voice and chosen emoji, avoid unrequested extra taglines, leave **1 blank line** above the hashtag block, and cap at **`<= 5` relevant hashtags**.
