from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from pydantic import BaseModel
from typing import Optional
from app.db.session import get_db
from app.models.inventory import Product, ProductCategory
from app.models.user import User
from app.core.deps import get_current_user

router = APIRouter(prefix="/inventory", tags=["Inventory"])

class ProductIn(BaseModel):
    sku: str
    name: str
    category: ProductCategory = ProductCategory.finished_good
    unit: str = "pcs"
    cost_price: float = 0.0
    sale_price: float = 0.0
    tax_rate: float = 18.0
    stock_qty: float = 0.0
    reorder_qty: float = 10.0
    warehouse: str = "Main"
    hsn_code: Optional[str] = None

@router.get("/products")
async def list_products(category: Optional[ProductCategory] = None, low_stock: bool = False, search: Optional[str] = None, page: int = Query(1,ge=1), size: int = Query(20,ge=1,le=100), db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    q = select(Product)
    if category: q = q.where(Product.category == category)
    if low_stock: q = q.where(Product.stock_qty <= Product.reorder_qty)
    if search: q = q.where(Product.name.ilike("%" + search + "%"))
    total = await db.scalar(select(func.count()).select_from(q.subquery()))
    result = await db.execute(q.offset((page-1)*size).limit(size))
    return {"total": total, "items": result.scalars().all()}

@router.post("/products", status_code=201)
async def create_product(data: ProductIn, db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    product = Product(**data.model_dump())
    db.add(product)
    await db.flush()
    return {"id": product.id, "message": "Product created"}

@router.get("/dashboard")
async def inv_dashboard(db: AsyncSession = Depends(get_db), _: User = Depends(get_current_user)):
    total = await db.scalar(select(func.count(Product.id)))
    low = await db.scalar(select(func.count(Product.id)).where(Product.stock_qty <= Product.reorder_qty))
    value = await db.scalar(select(func.sum(Product.stock_qty * Product.cost_price)))
    return {"total_products": total, "low_stock_alerts": low, "inventory_value": round(value or 0, 2)}
