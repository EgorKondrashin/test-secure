from collections.abc import Iterable
from contextlib import AbstractContextManager, nullcontext
from typing import Any

from pydantic import BaseModel
from sqlalchemy import insert
from sqlalchemy.ext.asyncio import AsyncSession

from tests.constants import BASE_ENDPOINT_URL


class BaseConfig(BaseModel):
    class Config:
        arbitrary_types_allowed = True


class TestDescription(BaseConfig):
    description: str = ""


class TestExpectation(BaseConfig):
    expected_error: AbstractContextManager = nullcontext()
    expected_status: int = 200
    expected_data: Any = None


class BaseTestCase(TestDescription, TestExpectation):
    data: dict | None = None


class RequestTestCase(BaseTestCase):
    url: str = BASE_ENDPOINT_URL
    headers: dict | None = None


async def bulk_save_models(
    session: AsyncSession,
    model,
    data: Iterable[dict[str, Any]],
    *,
    commit: bool = False,
) -> None:
    for values in data:
        await session.execute(insert(model).values(**values))

    if commit:
        await session.commit()
    else:
        await session.flush()


def normalize_org(org: dict) -> dict:
    data = dict(org)
    data["phones"] = sorted(data.get("phones", []))
    data["activities"] = sorted(data.get("activities", []), key=lambda item: item["id"])
    return data


def normalize_orgs(items: list[dict]) -> list[dict]:
    return sorted((normalize_org(item) for item in items), key=lambda item: item["id"])


def extract_ids(items: list[dict]) -> list[int]:
    return sorted(item["id"] for item in items)
