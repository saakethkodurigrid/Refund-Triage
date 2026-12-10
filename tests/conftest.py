import pytest
from fastapi.testclient import TestClient

from app.deps import get_fx_rates, get_orders_client
from app.main import app
from tests.fakes.orders import FakeFxRates, FakeOrdersClient


@pytest.fixture
def client() -> TestClient:
    app.dependency_overrides[get_orders_client] = FakeOrdersClient
    app.dependency_overrides[get_fx_rates] = FakeFxRates
    yield TestClient(app)
    app.dependency_overrides.clear()
