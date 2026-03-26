import pytest
from api.api_client import APIClient

@pytest.fixture
def client():
    # Создаем объект клиента один раз и отдаем в тест
    return APIClient()