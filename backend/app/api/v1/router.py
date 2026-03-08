from fastapi import APIRouter

from app.api.v1.endpoints import admin, auth, drivers, pricing, promotions, rides, users

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(drivers.router)
api_router.include_router(rides.router)
api_router.include_router(promotions.router)
api_router.include_router(pricing.router)
api_router.include_router(admin.router)
