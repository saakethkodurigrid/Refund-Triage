"""Real dependencies. Tests replace these with the fakes in tests/fakes/."""

from app.fx import FinanceFeedRates, FxRates
from app.orders_client import HttpOrdersClient, OrdersClient


def get_orders_client() -> OrdersClient:
    return HttpOrdersClient()


def get_fx_rates() -> FxRates:
    return FinanceFeedRates()
