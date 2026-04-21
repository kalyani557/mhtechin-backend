from sqlalchemy import Column, Integer, String, Float, Enum, Text
from app.db.base import Base, TimestampMixin
import enum

class ProductCategory(str, enum.Enum):
    raw_material = "raw_material"
    finished_good = "finished_good"
    consumable = "consumable"
    service = "service"

class Product(Base, TimestampMixin):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String(100), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(Enum(ProductCategory), default=ProductCategory.finished_good)
    unit = Column(String(20), default="pcs")
    cost_price = Column(Float, default=0.0)
    sale_price = Column(Float, default=0.0)
    tax_rate = Column(Float, default=18.0)
    stock_qty = Column(Float, default=0.0)
    reorder_qty = Column(Float, default=10.0)
    warehouse = Column(String(100), default="Main")
    barcode = Column(String(100), nullable=True)
    image_url = Column(String, nullable=True)
    hsn_code = Column(String(20), nullable=True)
