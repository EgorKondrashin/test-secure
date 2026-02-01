from starlette.status import HTTP_200_OK

from tests.constants import API_KEY_HEADER, BASE_ENDPOINT_URL
from tests.utils import RequestTestCase

TEST_BUILDINGS_LIST_PARAMS: list[RequestTestCase] = [
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/buildings/",
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=[1, 2, 3],
    ),
]

TEST_BUILDING_ORGANIZATIONS_PARAMS: list[RequestTestCase] = [
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/buildings/1/organizations",
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=[2, 3],
    ),
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/buildings/2/organizations",
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=[1, 6],
    ),
]
