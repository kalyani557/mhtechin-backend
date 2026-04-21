from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from pydantic import BaseModel
from typing import Optional
import random
from app.db.session import get_db
from app.models.crm import Lead, LeadStage
from app.models.user import User
from app.core.deps import get_current_user

router = APIRouter(prefix="/crm", tags=["CRM"])

class LeadIn(BaseModel):
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    company: Optional[str] = None
    stage: LeadStage = LeadStage.new
    expected_revenue: float = 0.0
    notes: Optional[str] = None

@router.get("/leads")
async def list_leads(stage: Optional[LeadStage] = None, search: Optional[str] = None, page: int = Query(1, ge=1), size: int = Query(20, ge=1, le=100), db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    q = select(Lead)
    if stage: q = q.where(Lead.stage == stage)
    if search: q = q.where(Lead.name.ilike("%" + search + "%"))
    total = await db.scalar(select(func.count()).select_from(q.subquery()))
    leads = await db.execute(q.offset((page-1)*size).limit(size).order_by(Lead.created_at.desc()))
    items = leads.scalars().all()
    return {"total": total, "items": [{"id": l.id, "name": l.name, "email": l.email, "stage": l.stage, "expected_revenue": l.expected_revenue, "ai_score": l.ai_score} for l in items]}

@router.post("/leads", status_code=201)
async def create_lead(data: LeadIn, db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    lead = Lead(**data.model_dump(), ai_score=round(random.uniform(20, 95), 1))
    db.add(lead)
    await db.flush()
    return {"id": lead.id, "ai_score": lead.ai_score}

@router.get("/pipeline")
async def pipeline(db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    result = await db.execute(select(Lead.stage, func.count(Lead.id), func.sum(Lead.expected_revenue)).group_by(Lead.stage))
    return [{"stage": r[0], "count": r[1], "total_revenue": r[2] or 0} for r in result.all()]
