from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import Any, Generic, Never, TypeVar

from sqlalchemy import delete, insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import BaseModel


class AbstractRepository(ABC):
    @abstractmethod
    async def add_one(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def add_one_and_get_id(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def add_one_and_get_obj(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def bulk_add(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def get_by_filter_one_or_none(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def get_by_filter_all(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def update_one_by_id(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def delete_by_filter(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def delete_by_ids(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError

    @abstractmethod
    async def delete_all(self, *args: Any, **kwargs: Any) -> Never:
        raise NotImplementedError


M = TypeVar("M", bound=BaseModel)


class SqlAlchemyRepository(AbstractRepository, Generic[M]):
    _model: type[M]

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add_one(self, **kwargs: Any) -> None:
        query = insert(self._model).values(**kwargs)
        await self._session.execute(query)

    async def add_one_and_get_id(self, **kwargs: Any):
        query = insert(self._model).values(**kwargs).returning(self._model.id)
        res = await self._session.execute(query)
        return res.scalar_one()

    async def add_one_and_get_obj(self, **kwargs: Any) -> M:
        query = insert(self._model).values(**kwargs).returning(self._model)
        res = await self._session.execute(query)
        return res.scalar_one()

    async def bulk_add(self, values: Sequence[dict[str, Any]]) -> None:
        query = insert(self._model).values(values)
        await self._session.execute(query)

    async def get_by_filter_one_or_none(self, **kwargs: Any) -> M | None:
        query = select(self._model).filter_by(**kwargs)
        res = await self._session.execute(query)
        return res.unique().scalar_one_or_none()

    async def get_by_filter_all(self, **kwargs: Any) -> Sequence[M]:
        query = select(self._model).filter_by(**kwargs)
        res = await self._session.execute(query)
        return res.scalars().all()

    async def update_one_by_id(self, obj_id: int, **kwargs: Any) -> M | None:
        query = update(self._model).filter(self._model.id == obj_id).values(**kwargs).returning(self._model)
        res = await self._session.execute(query)
        return res.scalar_one_or_none()

    async def delete_by_filter(self, **kwargs: Any) -> None:
        query = delete(self._model).filter_by(**kwargs)
        await self._session.execute(query)

    async def delete_by_ids(self, *args: int) -> None:
        query = delete(self._model).filter(self._model.id.in_(args))
        await self._session.execute(query)

    async def delete_all(self) -> None:
        query = delete(self._model)
        await self._session.execute(query)
