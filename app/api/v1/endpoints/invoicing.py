from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from typing import Optional, List
import uuid
from app.db.session import get_db
from app.models.invoice import Invoice
from app.models.user import User
from app.core.deps import get_current_user

router = APIRouter(prefix="/invoicing", tags=["Invoicing"])

class LineItem(BaseModel):
    name: str
    qty: float
    rate: float
    tax_rate: float = 18.0

class InvoiceIn(BaseModel):
    customer_name: str
    customer_email: Optional[str] = None
    customer_gstin: Optional[str] = None
    line_items: List[LineItem]
    notes: Optional[str] = None
    currency: str = "INR"

@router.get("/invoices")
async def list_invoices(db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    result = await db.execute(select(Invoice).order_by(Invoice.created_at.desc()))
    return result.scalars().all()

@router.post("/invoices", status_code=201)
async def create_invoice(data: InvoiceIn, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    subtotal = sum(i.qty * i.rate for i in data.line_items)
    tax = sum(i.qty * i.rate * (i.tax_rate/100) for i in data.line_items)
    total = subtotal + tax
    num = "INV-" + uuid.uuid4().hex[:8].upper()
    inv = Invoice(invoice_number=num, customer_name=data.customer_name, customer_email=data.customer_email, customer_gstin=data.customer_gstin, line_items=[i.model_dump() for i in data.line_items], subtotal=round(subtotal,2), tax_amount=round(tax,2), total=round(total,2), currency=data.currency, notes=data.notes, created_by_id=current_user.id)
    db.add(inv)
    await db.flush()
    return {"id": inv.id, "invoice_number": inv.invoice_number, "total": inv.total}
