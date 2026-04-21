from fastapi import APIRouter
from app.api.v1.endpoints import auth, crm, invoicing, hr, inventory, files, notifications, analytics

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(crm.router)
api_router.include_router(invoicing.router)
api_router.include_router(hr.router)
api_router.include_router(inventory.router)
api_router.include_router(files.router)
api_router.include_router(notifications.router)
api_router.include_router(analytics.router)
