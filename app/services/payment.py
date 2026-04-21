import hmac
import hashlib
import httpx
import logging
from app.core.config import settings
logger = logging.getLogger(__name__)

async def create_razorpay_order(amount, currency="INR", receipt=""):
    if not settings.RAZORPAY_KEY_ID:
        return {"id": "order_mock_" + receipt, "amount": amount, "currency": currency}
    async with httpx.AsyncClient(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET), timeout=15) as client:
        resp = await client.post("https://api.razorpay.com/v1/orders", json={"amount": amount, "currency": currency, "receipt": receipt})
        resp.raise_for_status()
        return resp.json()

def verify_razorpay_payment(order_id, payment_id, signature):
    if not settings.RAZORPAY_KEY_SECRET:
        return True
    msg = order_id + "|" + payment_id
    expected = hmac.new(settings.RAZORPAY_KEY_SECRET.encode(), msg.encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)
