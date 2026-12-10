"""Client for Northwind's Orders API.

AC-6: the Orders API can be slow. On timeout the caller routes the refund to human review.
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
        for attempt in range(3):  # retry flaky calls
            try:
                response = httpx.get(
                    f"{self.base_url}/orders/{order_id}", timeout=ORDERS_TIMEOUT_SECONDS
                )
                break
            except httpx.TimeoutException as exc:
                if attempt == 2:
                    raise OrdersTimeout(order_id) from exc
        if response.status_code == 404:
            raise OrderNotFound(order_id)
        response.raise_for_status()
        return Order.model_validate(response.json())
