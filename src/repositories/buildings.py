from sqlalchemy import select

from src.models import BuildingModel
from src.utils.repository import SqlAlchemyRepository


class BuildingRepository(SqlAlchemyRepository[BuildingModel]):
    _model = BuildingModel

    async def list_all(self) -> list[BuildingModel]:
        stmt = select(BuildingModel).order_by(BuildingModel.id)
        res = await self._session.execute(stmt)
        return res.scalars().all()

    async def list_coords(self) -> list[tuple[int, float, float]]:
        stmt = select(BuildingModel.id, BuildingModel.latitude, BuildingModel.longitude)
        res = await self._session.execute(stmt)
        return res.all()
