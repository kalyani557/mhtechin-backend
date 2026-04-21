from sqlalchemy import Column, Integer, String, Float, Date, Enum, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base, TimestampMixin
import enum

class EmploymentType(str, enum.Enum):
    full_time = "full_time"
    part_time = "part_time"
    contract = "contract"
    intern = "intern"

class Employee(Base, TimestampMixin):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    employee_code = Column(String(20), unique=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    phone = Column(String(20), nullable=True)
    department = Column(String(100), nullable=True)
    designation = Column(String(100), nullable=True)
    employment_type = Column(Enum(EmploymentType), default=EmploymentType.full_time)
    date_of_joining = Column(Date, nullable=True)
    basic_salary = Column(Float, default=0.0)
    pan_number = Column(String(20), nullable=True)
    pf_number = Column(String(30), nullable=True)
    esi_number = Column(String(30), nullable=True)
    bank_account = Column(String(30), nullable=True)
    bank_ifsc = Column(String(20), nullable=True)
    avatar_url = Column(String, nullable=True)
    manager_id = Column(Integer, ForeignKey("employees.id"), nullable=True)
    manager = relationship("Employee", remote_side=[id])
