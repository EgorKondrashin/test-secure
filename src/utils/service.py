import functools
from abc import ABC, abstractmethod
from collections.abc import Awaitable, Callable, Sequence
from typing import Any, Never, TypeVar, overload

from fastapi import Depends, HTTPException
from starlette.status import HTTP_404_NOT_FOUND

from src.utils.repository import AbstractRepository
from src.utils.unit_of_work import AbstractUnitOfWork, UnitOfWork

T = TypeVar("T", bound=Callable[..., Awaitable[Any]])


@overload
def transaction_mode(_func: T) -> T: ...
@overload
def transaction_mode(*, auto_flush: bool) -> Callable[[T], T]: ...


def transaction_mode(_func: T | None = None, *, auto_flush: bool = False) -> T | Callable[[T], T]:
    def decorator(func: T) -> T:
        @functools.wraps(func)
        async def wrapper(self: AbstractService, *args: Any, **kwargs: Any) -> Any:
            if self.uow.is_open:
                res = await func(self, *args, **kwargs)
                if auto_flush:
                    await self.uow.flush()
                return res
            async with self.uow:
                return await func(self, *args, **kwargs)

        return wrapper

    if _func is None:
        return decorator
    return decorator(_func)


class AbstractService(ABC):
    uow: AbstractUnitOfWork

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


class BaseService(AbstractService):
    _repo: str | None = None

    def __init__(self, uow: UnitOfWork = Depends()) -> None:
        self.uow = uow
        if not hasattr(self, "_repo") or self._repo is None:
            raise AttributeError(f"Attribute '_repo' is required for class {self.__class__.__name__}")

    @transaction_mode
    async def add_one(self, **kwargs: Any) -> None:
        await self._get_related_repo().add_one(**kwargs)

    @transaction_mode
    async def add_one_and_get_id(self, **kwargs: Any):
        return await self._get_related_repo().add_one_and_get_id(**kwargs)

    @transaction_mode
    async def add_one_and_get_obj(self, **kwargs: Any) -> Any:
        return await self._get_related_repo().add_one_and_get_obj(**kwargs)

    @transaction_mode
    async def bulk_add(self, values: Sequence[dict[str, Any]]) -> None:
        await self._get_related_repo().bulk_add(values=values)

    @transaction_mode
    async def get_by_filter_one_or_none(self, **kwargs: Any) -> Any:
        return await self._get_related_repo().get_by_filter_one_or_none(**kwargs)

    @transaction_mode
    async def get_by_filter_all(self, **kwargs: Any) -> Sequence[Any]:
        return await self._get_related_repo().get_by_filter_all(**kwargs)

    @transaction_mode
    async def update_one_by_id(self, obj_id: int, **kwargs: Any) -> Any:
        return await self._get_related_repo().update_one_by_id(obj_id=obj_id, **kwargs)

    @transaction_mode
    async def delete_by_filter(self, **kwargs: Any) -> None:
        await self._get_related_repo().delete_by_filter(**kwargs)

    @transaction_mode
    async def delete_by_ids(self, *args: int) -> None:
        await self._get_related_repo().delete_by_ids(*args)

    @transaction_mode
    async def delete_all(self) -> None:
        await self._get_related_repo().delete_all()

    @staticmethod
    def check_existence(obj: Any, details: str) -> None:
        if not obj:
            raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail=details)

    def _get_related_repo(self) -> AbstractRepository:
        return getattr(self.uow, self._repo)
