from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from pydantic import BaseModel
from typing import Optional
from datetime import date
from app.db.session import get_db
from app.models.employee import Employee, EmploymentType
from app.models.user import User
from app.core.deps import get_current_user

router = APIRouter(prefix="/hr", tags=["HR"])

class EmployeeIn(BaseModel):
    employee_code: str
    full_name: str
    email: str
    phone: Optional[str] = None
    department: Optional[str] = None
    designation: Optional[str] = None
    employment_type: EmploymentType = EmploymentType.full_time
    date_of_joining: Optional[date] = None
    basic_salary: float = 0.0
    pan_number: Optional[str] = None
    manager_id: Optional[int] = None

@router.get("/employees")
async def list_employees(department: Optional[str] = None, search: Optional[str] = None, page: int = Query(1,ge=1), size: int = Query(20,ge=1,le=100), db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    q = select(Employee)
    if department: q = q.where(Employee.department == department)
    if search: q = q.where(Employee.full_name.ilike("%" + search + "%"))
    total = await db.scalar(select(func.count()).select_from(q.subquery()))
    result = await db.execute(q.offset((page-1)*size).limit(size))
    return {"total": total, "items": result.scalars().all()}

@router.post("/employees", status_code=201)
async def create_employee(data: EmployeeIn, db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    emp = Employee(**data.model_dump())
    db.add(emp)
    await db.flush()
    return {"id": emp.id, "message": "Employee created"}

@router.get("/org-chart")
async def org_chart(db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    result = await db.execute(select(Employee.id, Employee.full_name, Employee.designation, Employee.department, Employee.manager_id))
    return [{"id": r.id, "name": r.full_name, "title": r.designation, "department": r.department, "manager_id": r.manager_id} for r in result.all()]
