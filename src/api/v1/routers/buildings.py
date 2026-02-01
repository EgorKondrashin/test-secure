from fastapi import APIRouter, Depends

from src.api.v1.services.buildings import BuildingService
from src.api.v1.services.organizations import OrganizationService
from src.schemas.building import BuildingOut
from src.schemas.organization import OrganizationOut
from src.utils.security import api_key_auth

router = APIRouter(
    prefix="/buildings",
    dependencies=[Depends(api_key_auth)],
)


@router.get("/", response_model=list[BuildingOut])
async def list_buildings(
    service: BuildingService = Depends(),
):
    return await service.list_all()


@router.get("/{building_id}/organizations", response_model=list[OrganizationOut])
async def list_organizations_in_building(
    building_id: int,
    service: OrganizationService = Depends(),
):
    return await service.list_by_building(building_id)
