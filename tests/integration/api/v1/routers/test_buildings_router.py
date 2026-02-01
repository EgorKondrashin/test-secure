import pytest
from httpx import AsyncClient

from tests.fixtures import testing_cases
from tests.utils import RequestTestCase, extract_ids


class TestBuildingsRouter:
    @staticmethod
    @pytest.mark.usefixtures("setup_data")
    @pytest.mark.parametrize("case", testing_cases.TEST_BUILDINGS_LIST_PARAMS)
    async def test_list(case: RequestTestCase, async_client: AsyncClient) -> None:
        response = await async_client.get(case.url, headers=case.headers)
        assert response.status_code == case.expected_status
        assert extract_ids(response.json()) == case.expected_data

    @staticmethod
    @pytest.mark.usefixtures("setup_data")
    @pytest.mark.parametrize("case", testing_cases.TEST_BUILDING_ORGANIZATIONS_PARAMS)
    async def test_list_organizations(case: RequestTestCase, async_client: AsyncClient) -> None:
        response = await async_client.get(case.url, headers=case.headers)
        assert response.status_code == case.expected_status
        assert extract_ids(response.json()) == case.expected_data
