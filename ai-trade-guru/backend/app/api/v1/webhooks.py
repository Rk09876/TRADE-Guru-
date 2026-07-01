import hmac
import hashlib

from fastapi import APIRouter, Request, HTTPException

from app.core.config import settings

router = APIRouter()


@router.post("/razorpay")
async def razorpay_webhook(request: Request):
    body = await request.body()
    signature = request.headers.get("X-Razorpay-Signature", "")

    expected_signature = hmac.new(
        settings.RAZORPAY_WEBHOOK_SECRET.encode(),
        body,
        hashlib.sha256,
    ).hexdigest()

    if not hmac.compare_digest(expected_signature, signature):
        raise HTTPException(status_code=400, detail="Invalid webhook signature")

    payload = await request.json()
    event = payload.get("event")

    # TODO: handle event types - payment.captured, subscription.charged, etc.
    # Route to appropriate handler based on `event`

    return {"status": "received", "event": event}
