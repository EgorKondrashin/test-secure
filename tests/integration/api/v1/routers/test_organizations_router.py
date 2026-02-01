import pytest
from httpx import AsyncClient

from tests.fixtures import testing_cases
from tests.utils import RequestTestCase, extract_ids, normalize_org


class TestOrganizationsRouter:
    @staticmethod
    @pytest.mark.usefixtures("setup_data")
    @pytest.mark.parametrize("case", testing_cases.TEST_ORGANIZATION_GET_PARAMS)
    async def test_get(case: RequestTestCase, async_client: AsyncClient) -> None:
        response = await async_client.get(case.url, headers=case.headers)
        assert response.status_code == case.expected_status
        if case.expected_status == 200:
            assert normalize_org(response.json()) == normalize_org(case.expected_data)
        else:
            assert response.json().get("detail") == "Organization not found"

    @staticmethod
    @pytest.mark.usefixtures("setup_data")
    @pytest.mark.parametrize("case", testing_cases.TEST_ORGANIZATION_SEARCH_BY_NAME_PARAMS)
    async def test_search_by_name(case: RequestTestCase, async_client: AsyncClient) -> None:
        response = await async_client.get(case.url, headers=case.headers)
        assert response.status_code == case.expected_status
        assert extract_ids(response.json()) == case.expected_data

    @staticmethod
    @pytest.mark.usefixtures("setup_data")
    @pytest.mark.parametrize("case", testing_cases.TEST_ORGANIZATION_SEARCH_BY_ACTIVITY_NAME_PARAMS)
    async def test_search_by_activity_name(case: RequestTestCase, async_client: AsyncClient) -> None:
        response = await async_client.get(case.url, headers=case.headers)
        assert response.status_code == case.expected_status
        assert extract_ids(response.json()) == case.expected_data

    @staticmethod
    @pytest.mark.usefixtures("setup_data")
    @pytest.mark.parametrize("case", testing_cases.TEST_ORGANIZATION_LIST_BY_ACTIVITY_PARAMS)
    async def test_list_by_activity(case: RequestTestCase, async_client: AsyncClient) -> None:
        response = await async_client.get(case.url, headers=case.headers)
        assert response.status_code == case.expected_status
        assert extract_ids(response.json()) == case.expected_data

    @staticmethod
    @pytest.mark.usefixtures("setup_data")
    @pytest.mark.parametrize("case", testing_cases.TEST_ORGANIZATION_LIST_BY_RADIUS_PARAMS)
    async def test_list_by_radius(case: RequestTestCase, async_client: AsyncClient) -> None:
        response = await async_client.get(case.url, headers=case.headers)
        assert response.status_code == case.expected_status
        assert extract_ids(response.json()) == case.expected_data

    @staticmethod
    @pytest.mark.usefixtures("setup_data")
    @pytest.mark.parametrize("case", testing_cases.TEST_ORGANIZATION_LIST_BY_BOX_PARAMS)
    async def test_list_by_box(case: RequestTestCase, async_client: AsyncClient) -> None:
        response = await async_client.get(case.url, headers=case.headers)
        assert response.status_code == case.expected_status
        assert extract_ids(response.json()) == case.expected_data
