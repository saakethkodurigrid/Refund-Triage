"""The real Orders API client (app/orders_client.py), with httpx.get patched out.

The fakes in tests/fakes/ stand in for this client in the API tests, so these tests are what
stop the AC-6 retry bug from REVIEW.md coming back. No test here touches the network.
"""

import httpx
import pytest

from app.orders_client import (
    ORDERS_TIMEOUT_SECONDS,
    HttpOrdersClient,
    OrderNotFound,
    OrdersTimeout,
)

BASE_URL = "https://orders.test"


def _record_calls(monkeypatch, behaviour):
    """Replace httpx.get with `behaviour` and return the list of (url, kwargs) it was called with."""
    calls = []

    def fake_get(url, **kwargs):
        calls.append((url, kwargs))
        return behaviour(url, **kwargs)

    monkeypatch.setattr(httpx, "get", fake_get)
    return calls


# AC-6: IF the Orders API takes over 2 s, THEN route to human_review. The client must give up
# after one call with a 2 s timeout: no retries, so the wait can't multiply.
def test_ac6_real_client_one_call_with_2s_timeout(monkeypatch):
    def slow(url, **kwargs):
        raise httpx.ReadTimeout("too slow")

    calls = _record_calls(monkeypatch, slow)

    with pytest.raises(OrdersTimeout):
        HttpOrdersClient(BASE_URL).get_order("ORD-1001")

    assert len(calls) == 1
    assert calls[0][1]["timeout"] == 2.0
    assert ORDERS_TIMEOUT_SECONDS == 2.0


# AC-3: IF the order doesn't exist, THEN 404 ORDER_NOT_FOUND. The client turns the Orders API's
# 404 into OrderNotFound, which the route maps to the 404 body.
def test_ac3_real_client_404_raises_order_not_found(monkeypatch):
    def missing(url, **kwargs):
        return httpx.Response(404, request=httpx.Request("GET", url))

    calls = _record_calls(monkeypatch, missing)

    with pytest.raises(OrderNotFound):
        HttpOrdersClient(BASE_URL).get_order("ORD-9999")

    assert calls[0][0] == f"{BASE_URL}/orders/ORD-9999"


# AC-7 depends on the flag coming through from the Orders API.
def test_ac7_real_client_reads_flagged_account(monkeypatch):
    def flagged(url, **kwargs):
        return httpx.Response(
            200,
            json={"order_id": "ORD-2002", "customer_flagged": True},
            request=httpx.Request("GET", url),
        )

    _record_calls(monkeypatch, flagged)

    order = HttpOrdersClient(BASE_URL).get_order("ORD-2002")

    assert order.customer_flagged is True
