from src.schemas.activity import ActivityOut
from src.schemas.building import BuildingOut
from src.schemas.organization import OrganizationOut
from src.utils.geo import haversine_km
from src.utils.service import BaseService, transaction_mode


def org_to_schema(org) -> OrganizationOut:
    return OrganizationOut(
        id=org.id,
        name=org.name,
        building=BuildingOut.model_validate(org.building),
        phones=[p.number for p in org.phones],
        activities=[ActivityOut.model_validate(a) for a in org.activities],
    )


class OrganizationService(BaseService):
    _repo = "organization"

    @transaction_mode
    async def get_by_id(self, organization_id: int) -> OrganizationOut:
        org = await self.uow.organization.get_by_id(organization_id)
        self.check_existence(org, "Organization not found")
        return org_to_schema(org)

    @transaction_mode
    async def list_by_building(self, building_id: int) -> list[OrganizationOut]:
        orgs = await self.uow.organization.list_by_building(building_id)
        return [org_to_schema(o) for o in orgs]

    @transaction_mode
    async def list_by_activity(self, activity_id: int) -> list[OrganizationOut]:
        orgs = await self.uow.organization.list_by_activity(activity_id)
        return [org_to_schema(o) for o in orgs]

    @transaction_mode
    async def list_by_activity_name(self, name: str) -> list[OrganizationOut]:
        activity = await self.uow.activity.get_by_name(name)
        if not activity:
            return []
        ids = await self.uow.activity.get_descendant_ids(activity.id)
        orgs = await self.uow.organization.list_by_activity_ids(ids)
        return [org_to_schema(o) for o in orgs]

    @transaction_mode
    async def search_by_name(self, name: str) -> list[OrganizationOut]:
        orgs = await self.uow.organization.search_by_name(name)
        return [org_to_schema(o) for o in orgs]

    @transaction_mode
    async def list_by_radius(self, lat: float, lon: float, radius_km: float) -> list[OrganizationOut]:
        coords = await self.uow.building.list_coords()
        matched_ids = [bid for bid, b_lat, b_lon in coords if haversine_km(lat, lon, b_lat, b_lon) <= radius_km]
        orgs = await self.uow.organization.list_by_building_ids(matched_ids)
        return [org_to_schema(o) for o in orgs]

    @transaction_mode
    async def list_by_box(self, lat_min: float, lat_max: float, lon_min: float, lon_max: float) -> list[OrganizationOut]:
        orgs = await self.uow.organization.list_by_box(lat_min, lat_max, lon_min, lon_max)
        return [org_to_schema(o) for o in orgs]
