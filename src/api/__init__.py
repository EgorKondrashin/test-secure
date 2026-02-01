__all__ = ["router"]

from fastapi import APIRouter

from src.api.v1.routers import v1_buildings_router, v1_organizations_router

router = APIRouter()
router.include_router(v1_organizations_router, prefix="/v1", tags=["Organizations | v1"])
router.include_router(v1_buildings_router, prefix="/v1", tags=["Buildings | v1"])
