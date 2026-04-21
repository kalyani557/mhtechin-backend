from fastapi import APIRouter, Depends, BackgroundTasks
from pydantic import BaseModel, EmailStr
from app.core.deps import get_current_user
from app.models.user import User
from app.services.email import send_custom_email
from app.services.sms import send_sms

router = APIRouter(prefix="/notifications", tags=["Notifications"])

class EmailPayload(BaseModel):
    to: EmailStr
    subject: str
    body: str

class SMSPayload(BaseModel):
    phone: str
    message: str

@router.post("/email")
async def send_email_ep(data: EmailPayload, bg: BackgroundTasks, _: User = Depends(get_current_user)):
    bg.add_task(send_custom_email, data.to, data.subject, data.body)
    return {"message": "Email queued"}

@router.post("/sms")
async def send_sms_ep(data: SMSPayload, bg: BackgroundTasks, _: User = Depends(get_current_user)):
    bg.add_task(send_sms, data.phone, data.message)
    return {"message": "SMS queued"}
