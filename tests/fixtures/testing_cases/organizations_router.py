from starlette.status import HTTP_200_OK, HTTP_404_NOT_FOUND

from tests.constants import API_KEY_HEADER, BASE_ENDPOINT_URL
from tests.utils import RequestTestCase

ORGANIZATION_1 = {
    "id": 1,
    "name": "ООО Рога и Копыта",
    "building": {
        "id": 2,
        "address": "г. Москва, ул. Блюхера 32/1",
        "latitude": 55.7858,
        "longitude": 37.6466,
    },
    "phones": ["2-222-222", "3-333-333"],
    "activities": [
        {
            "id": 2,
            "name": "Мясная продукция",
            "parent_id": 1,
            "depth": 2,
        },
        {
            "id": 3,
            "name": "Молочная продукция",
            "parent_id": 1,
            "depth": 2,
        },
    ],
}

TEST_ORGANIZATION_GET_PARAMS: list[RequestTestCase] = [
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/organizations/1",
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=ORGANIZATION_1,
    ),
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/organizations/999",
        headers=API_KEY_HEADER,
        expected_status=HTTP_404_NOT_FOUND,
        expected_data={},
    ),
]

TEST_ORGANIZATION_SEARCH_BY_NAME_PARAMS: list[RequestTestCase] = [
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/organizations/search?name=Авто",
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=[4, 5, 6],
    ),
]

TEST_ORGANIZATION_SEARCH_BY_ACTIVITY_NAME_PARAMS: list[RequestTestCase] = [
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/organizations/search/by-activity?name=Еда",
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=[1, 2, 3],
    ),
]

TEST_ORGANIZATION_LIST_BY_ACTIVITY_PARAMS: list[RequestTestCase] = [
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/organizations/by-activity/2",
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=[1, 3],
    ),
]

TEST_ORGANIZATION_LIST_BY_RADIUS_PARAMS: list[RequestTestCase] = [
    RequestTestCase(
        url=f"{BASE_ENDPOINT_URL}/organizations/geo/radius?lat=55.7558&lon=37.6176&radius_km=2",
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=[2, 3, 4, 5],
    ),
]

TEST_ORGANIZATION_LIST_BY_BOX_PARAMS: list[RequestTestCase] = [
    RequestTestCase(
        url=(
            f"{BASE_ENDPOINT_URL}/organizations/geo/box?lat_min=55.75&lat_max=55.77&"
            f"lon_min=37.60&lon_max=37.62"
        ),
        headers=API_KEY_HEADER,
        expected_status=HTTP_200_OK,
        expected_data=[2, 3, 4, 5],
    ),
]
