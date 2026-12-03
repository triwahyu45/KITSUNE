# Meta Official Instagram Messaging API (Default Production Path)

Always prefer the official **Meta Instagram Messaging API** over UI automation/emulators for automated DM replies, comment-to-DM funnels, and customer support:

1. **Requirements**:
   - Instagram **Professional** account (Business or Creator) linked to a Meta App (`instagram_basic`, `instagram_manage_messages`, `pages_manage_metadata`).
   - HTTPS Webhook endpoint verifying `X-Hub-Signature-256` on every incoming event.
2. **Core Safety & Compliance Rules**:
   - **24-Hour Messaging Window**: Standard automated replies must stay inside Meta's 24-hour user-initiated window (never cold mass-DM).
   - **Bot Disclosure & Human Escalation**: Clearly identify automated assistants and route billing, complaints, or ambiguous intent to a human inbox queue.
   - **Zero Secret Leakage**: Store `IG_ACCESS_TOKEN` and `META_APP_SECRET` strictly in environment variables or secret manager.
3. **Reference**: `https://developers.facebook.com/documentation/business-messaging/instagram-messaging/overview`
