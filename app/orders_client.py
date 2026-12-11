"""Client for Northwind's Orders API.

AC-6: the Orders API can be slow. One call, a 2 second timeout and no retries, so a slow
call can't be repeated. httpx applies the timeout to each phase (connect, then each read),
so a server that trickles bytes can still take longer than 2 s in total; a hard total
deadline is open question Q3 in SPEC.md. On timeout the caller routes the refund to human
review.
"""

import os
from typing import Protocol

import httpx

from app.models import Order

ORDERS_TIMEOUT_SECONDS = 2.0  # AC-6 in SPEC.md


class OrderNotFound(Exception):
    pass


class OrdersTimeout(Exception):
    pass


class OrdersClient(Protocol):
    def get_order(self, order_id: str) -> Order: ...


class HttpOrdersClient:
    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = base_url or os.environ["ORDERS_API_URL"]

    def get_order(self, order_id: str) -> Order:
        try:
            response = httpx.get(
                f"{self.base_url}/orders/{order_id}", timeout=ORDERS_TIMEOUT_SECONDS
            )
        except httpx.TimeoutException as exc:
            raise OrdersTimeout(order_id) from exc
        if response.status_code == 404:
            raise OrderNotFound(order_id)
        response.raise_for_status()
        return Order.model_validate(response.json())
