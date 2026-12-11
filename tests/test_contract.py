"""Contract tests: responses match docs/contract.md exactly (PLAN.md step 6).

The AC tests check behaviour; these check shape, so the returns portal never sees a field,
value or body the contract doesn't list. If one fails, either fix the code or change the
contract with the portal team's sign-off. Never just loosen the test.
"""

from tests.helpers import refund

ROUTES = {"auto_approve", "human_review"}
REASON_CODES = {"UNDER_LIMIT", "OVER_LIMIT", "ORDERS_TIMEOUT", "FLAGGED_ACCOUNT"}


def test_contract_200_has_exactly_the_contract_fields(client):
    for body in (
        refund(40),
        refund(620),
        refund(40, order_id="ORD-2002"),
        refund(40, order_id="ORD-SLOW"),
    ):
        r = client.post("/triage", json=body)
        assert r.status_code == 200
        data = r.json()
        assert set(data) == {"route", "reason_code", "amount_usd"}
        assert data["route"] in ROUTES
        assert data["reason_code"] in REASON_CODES
        assert isinstance(data["amount_usd"], float)


def test_contract_error_bodies_are_exact(client):
    assert client.post("/triage", json=refund(order_id=None)).json() == {"code": "MISSING_ORDER_ID"}
    assert client.post("/triage", json=refund(order_id="ORD-9999")).json() == {
        "code": "ORDER_NOT_FOUND"
    }


def test_contract_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}
