"""Fakes for the Orders API and Finance's FX feed. Tests never call the real systems."""

from app.models import Currency, Order
from app.orders_client import OrderNotFound, OrdersTimeout

KNOWN_ORDERS = {
    "ORD-1001": Order(order_id="ORD-1001"),
    "ORD-2002": Order(order_id="ORD-2002", customer_flagged=True),
}
SLOW_ORDERS = {"ORD-SLOW"}

FAKE_RATES = {"USD": 1.0, "EUR": 1.08, "GBP": 1.27}


class FakeOrdersClient:
    def get_order(self, order_id: str) -> Order:
        if order_id in SLOW_ORDERS:
            raise OrdersTimeout(order_id)
        if order_id not in KNOWN_ORDERS:
            raise OrderNotFound(order_id)
        return KNOWN_ORDERS[order_id]


class FakeFxRates:
    def to_usd(self, amount: float, currency: Currency) -> float:
        return round(amount * FAKE_RATES[currency], 2)
