from sqlalchemy import select

from src.models import ActivityModel
from src.utils.repository import SqlAlchemyRepository


class ActivityRepository(SqlAlchemyRepository[ActivityModel]):
    _model = ActivityModel

    async def get_by_id(self, activity_id: int) -> ActivityModel | None:
        return await self._session.get(ActivityModel, activity_id)

    async def get_by_name(self, name: str) -> ActivityModel | None:
        stmt = select(ActivityModel).where(ActivityModel.name == name)
        res = await self._session.execute(stmt)
        return res.scalar_one_or_none()

    async def get_descendant_ids(self, root_id: int) -> list[int]:
        base = select(ActivityModel.id, ActivityModel.parent_id).where(ActivityModel.id == root_id)
        cte = base.cte(recursive=True)
        cte = cte.union_all(select(ActivityModel.id, ActivityModel.parent_id).where(ActivityModel.parent_id == cte.c.id))
        res = await self._session.execute(select(cte.c.id))
        return res.scalars().all()
