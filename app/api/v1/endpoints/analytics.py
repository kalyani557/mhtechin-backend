from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.db.session import get_db
from app.models.user import User
from app.models.crm import Lead, LeadStage
from app.models.invoice import Invoice, InvoiceStatus
from app.models.employee import Employee
from app.models.inventory import Product
from app.core.deps import get_current_user

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/dashboard")
async def dashboard(db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    revenue = await db.scalar(select(func.sum(Invoice.total)).where(Invoice.status == InvoiceStatus.paid)) or 0
    pending = await db.scalar(select(func.sum(Invoice.total)).where(Invoice.status == InvoiceStatus.sent)) or 0
    total_leads = await db.scalar(select(func.count(Lead.id))) or 0
    won_leads = await db.scalar(select(func.count(Lead.id)).where(Lead.stage == LeadStage.won)) or 0
    employees = await db.scalar(select(func.count(Employee.id))) or 0
    low_stock = await db.scalar(select(func.count(Product.id)).where(Product.stock_qty <= Product.reorder_qty)) or 0
    win_rate = round((won_leads/total_leads*100) if total_leads else 0, 1)
    return {"kpis": {"total_revenue": round(revenue,2), "pending_revenue": round(pending,2), "total_leads": total_leads, "won_leads": won_leads, "win_rate": win_rate, "total_employees": employees, "low_stock_alerts": low_stock}}
