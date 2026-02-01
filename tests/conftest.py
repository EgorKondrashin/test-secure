import asyncio
import os
from pathlib import Path
from collections.abc import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine

os.environ.setdefault("MODE", "TEST")
os.environ.setdefault("API_KEY", "dev-key")
os.environ.setdefault("DATABASE_URL", "sqlite+aiosqlite:///./data/test.db")

db_url = os.environ.get("DATABASE_URL", "")
if db_url.startswith("sqlite+aiosqlite:///") and "///:memory:" not in db_url:
    db_path = Path(db_url.replace("sqlite+aiosqlite:///", "")).expanduser().resolve()
    db_path.parent.mkdir(parents=True, exist_ok=True)

from src.config import settings
from src.main import app
from src.models import (
    ActivityModel,
    BaseModel,
    BuildingModel,
    OrganizationModel,
    PhoneModel,
    organization_activities,
)
from src.utils.unit_of_work import UnitOfWork
from tests.fixtures import FakeUnitOfWork
from tests.fixtures.db_mocks import (
    ACTIVITIES,
    BUILDINGS,
    ORGANIZATION_ACTIVITIES,
    ORGANIZATIONS,
    PHONES,
)
from tests.utils import bulk_save_models


@pytest.fixture(scope="session")
def event_loop(request: pytest.FixtureRequest) -> asyncio.AbstractEventLoop:
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="session")
async def db_engine() -> AsyncGenerator[AsyncEngine, None]:
    engine = create_async_engine(
        settings.DB_URL,
        echo=False,
        future=True,
    )

    async with engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.drop_all)
        await conn.run_sync(BaseModel.metadata.create_all)

    yield engine

    await engine.dispose()


@pytest_asyncio.fixture
async def transaction_session(db_engine: AsyncEngine) -> AsyncGenerator[AsyncSession, None]:
    connection = await db_engine.connect()
    await connection.begin()
    session = AsyncSession(bind=connection, expire_on_commit=False)

    yield session

    await session.rollback()
    await connection.close()


@pytest_asyncio.fixture
def fake_uow(transaction_session: AsyncSession) -> FakeUnitOfWork:
    _fake_uow = FakeUnitOfWork(transaction_session)
    yield _fake_uow


@pytest_asyncio.fixture
async def async_client(fake_uow: FakeUnitOfWork) -> AsyncGenerator[AsyncClient, None]:
    app.dependency_overrides[UnitOfWork] = lambda: fake_uow
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac
    app.dependency_overrides = {}


@pytest_asyncio.fixture
async def setup_data(transaction_session: AsyncSession) -> None:
    await bulk_save_models(transaction_session, BuildingModel, BUILDINGS)
    await bulk_save_models(transaction_session, ActivityModel, ACTIVITIES)
    await bulk_save_models(transaction_session, OrganizationModel, ORGANIZATIONS)
    await bulk_save_models(transaction_session, PhoneModel, PHONES)
    await bulk_save_models(transaction_session, organization_activities, ORGANIZATION_ACTIVITIES)
