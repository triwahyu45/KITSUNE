"""Official Meta Instagram Messaging API webhook starter (zero secrets in code)."""
import hashlib
import hmac
import os
from fastapi import FastAPI, HTTPException, Request

app = FastAPI()
VERIFY_TOKEN = os.environ["IG_VERIFY_TOKEN"]
APP_SECRET = os.environ["IG_APP_SECRET"].encode("utf-8")


@app.get("/webhook")
async def verify(request: Request):
    p = request.query_params
    if p.get("hub.mode") == "subscribe" and p.get("hub.verify_token") == VERIFY_TOKEN:
        return int(p["hub.challenge"])
    raise HTTPException(status_code=403, detail="Verification failed")


@app.post("/webhook")
async def receive(request: Request):
    raw = await request.body()
    sig = request.headers.get("x-hub-signature-256", "")
    expected = "sha256=" + hmac.new(APP_SECRET, raw, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        raise HTTPException(status_code=403, detail="Invalid signature")
    payload = await request.json()
    # Handle approved keyword replies with rate-limit queue here
    return {"ok": True, "entries": len(payload.get("entry", []))}
