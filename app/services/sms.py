import httpx
import logging
from app.core.config import settings
logger = logging.getLogger(__name__)

async def send_sms(phone, message):
    if settings.FAST2SMS_API_KEY:
        await _fast2sms(phone, message)
    else:
        logger.warning("No SMS provider configured. Message to " + phone + ": " + message)

async def _fast2sms(phone, message):
    clean = phone.replace("+91", "").replace(" ", "")
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            await client.post("https://www.fast2sms.com/dev/bulkV2", headers={"authorization": settings.FAST2SMS_API_KEY}, json={"route": "q", "message": message, "language": "english", "flash": 0, "numbers": clean})
        logger.info("SMS sent to " + phone)
    except Exception as e:
        logger.error("SMS failed: " + str(e))



