from sqlalchemy import Column, Integer, String, Float, Enum, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.db.base import Base, TimestampMixin
import enum

class LeadStage(str, enum.Enum):
    new = "new"
    qualified = "qualified"
    proposal = "proposal"
    negotiation = "negotiation"
    won = "won"
    lost = "lost"

class Lead(Base, TimestampMixin):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    company = Column(String(255), nullable=True)
    stage = Column(Enum(LeadStage), default=LeadStage.new)
    expected_revenue = Column(Float, default=0.0)
    ai_score = Column(Float, default=0.0)
    notes = Column(Text, nullable=True)
    assigned_to_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    assigned_to = relationship("User", foreign_keys=[assigned_to_id])
