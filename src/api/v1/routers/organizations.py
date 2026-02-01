from fastapi import APIRouter, Depends, Query

from src.api.v1.services.organizations import OrganizationService
from src.schemas.organization import OrganizationOut
from src.utils.security import api_key_auth

router = APIRouter(
    prefix="/organizations",
    dependencies=[Depends(api_key_auth)],
)


@router.get("/search", response_model=list[OrganizationOut])
async def search_by_name(
    name: str = Query(..., min_length=1),
    service: OrganizationService = Depends(),
):
    return await service.search_by_name(name)


@router.get("/search/by-activity", response_model=list[OrganizationOut])
async def search_by_activity(
    name: str = Query(..., min_length=1),
    service: OrganizationService = Depends(),
):
    return await service.list_by_activity_name(name)


@router.get("/by-activity/{activity_id}", response_model=list[OrganizationOut])
async def list_by_activity(
    activity_id: int,
    service: OrganizationService = Depends(),
):
    return await service.list_by_activity(activity_id)


@router.get("/geo/radius", response_model=list[OrganizationOut])
async def list_by_radius(
    lat: float = Query(...),
    lon: float = Query(...),
    radius_km: float = Query(..., gt=0),
    service: OrganizationService = Depends(),
):
    return await service.list_by_radius(lat, lon, radius_km)


@router.get("/geo/box", response_model=list[OrganizationOut])
async def list_by_box(
    lat_min: float = Query(...),
    lat_max: float = Query(...),
    lon_min: float = Query(...),
    lon_max: float = Query(...),
    service: OrganizationService = Depends(),
):
    return await service.list_by_box(lat_min, lat_max, lon_min, lon_max)


@router.get("/{organization_id}", response_model=OrganizationOut)
async def get_organization(
    organization_id: int,
    service: OrganizationService = Depends(),
):
    return await service.get_by_id(organization_id)
