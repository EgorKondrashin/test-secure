__all__ = ["FakeUnitOfWork", "db_mocks", "testing_cases"]

from types import TracebackType

from sqlalchemy.ext.asyncio import AsyncSession

from src.repositories import ActivityRepository, BuildingRepository, OrganizationRepository, PhoneRepository
from src.utils.unit_of_work import UnitOfWork
from tests.fixtures import db_mocks, testing_cases


class FakeUnitOfWork(UnitOfWork):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__()
        self._session = session

    async def __aenter__(self) -> None:
        self.organization = OrganizationRepository(self._session)
        self.building = BuildingRepository(self._session)
        self.activity = ActivityRepository(self._session)
        self.phone = PhoneRepository(self._session)

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        await self._session.flush()
