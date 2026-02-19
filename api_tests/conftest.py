
import pytest
from api_tests.services.api_client import ApiClient
from api_tests.utils.config import FAKESTORE_BASE_URL


@pytest.fixture(scope="session")
def api_client():
    return ApiClient(FAKESTORE_BASE_URL)
