from sqlalchemy import func, select
from sqlalchemy.orm import selectinload

from src.models import ActivityModel, BuildingModel, OrganizationModel
from src.utils.repository import SqlAlchemyRepository


class OrganizationRepository(SqlAlchemyRepository[OrganizationModel]):
    _model = OrganizationModel

    def _base(self):
        return select(OrganizationModel).options(
            selectinload(OrganizationModel.building),
            selectinload(OrganizationModel.phones),
            selectinload(OrganizationModel.activities),
        )

    async def get_by_id(self, organization_id: int) -> OrganizationModel | None:
        stmt = self._base().where(OrganizationModel.id == organization_id)
        res = await self._session.execute(stmt)
        return res.scalar_one_or_none()

    async def list_by_building(self, building_id: int) -> list[OrganizationModel]:
        stmt = self._base().where(OrganizationModel.building_id == building_id)
        res = await self._session.execute(stmt)
        return res.scalars().all()

    async def list_by_activity(self, activity_id: int) -> list[OrganizationModel]:
        stmt = self._base().join(OrganizationModel.activities).where(ActivityModel.id == activity_id)
        res = await self._session.execute(stmt)
        return res.scalars().unique().all()

    async def list_by_activity_ids(self, activity_ids: list[int]) -> list[OrganizationModel]:
        if not activity_ids:
            return []
        stmt = self._base().join(OrganizationModel.activities).where(ActivityModel.id.in_(activity_ids))
        res = await self._session.execute(stmt)
        return res.scalars().unique().all()

    async def search_by_name(self, name: str) -> list[OrganizationModel]:
        pattern = f"%{name}%"
        dialect = self._session.bind.dialect.name if self._session.bind else ""
        if dialect == "postgresql":
            stmt = self._base().where(OrganizationModel.name.ilike(pattern))
        else:
            stmt = self._base().where(OrganizationModel.name.like(pattern))
        res = await self._session.execute(stmt)
        return res.scalars().all()

    async def list_by_building_ids(self, building_ids: list[int]) -> list[OrganizationModel]:
        if not building_ids:
            return []
        stmt = self._base().where(OrganizationModel.building_id.in_(building_ids))
        res = await self._session.execute(stmt)
        return res.scalars().all()

    async def list_by_box(self, lat_min: float, lat_max: float, lon_min: float, lon_max: float) -> list[OrganizationModel]:
        stmt = (
            self._base()
            .join(OrganizationModel.building)
            .where(BuildingModel.latitude >= lat_min)
            .where(BuildingModel.latitude <= lat_max)
            .where(BuildingModel.longitude >= lon_min)
            .where(BuildingModel.longitude <= lon_max)
        )
        res = await self._session.execute(stmt)
        return res.scalars().unique().all()
