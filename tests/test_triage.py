"""One test (or more) per acceptance criterion in SPEC.md, named after its ID."""

from tests.helpers import refund


# AC-1: WHEN a refund exceeds $500, the API SHALL route it to human_review.
def test_ac1_over_500_goes_to_review(client):
    r = client.post("/triage", json=refund(620))
    assert r.status_code == 200
    assert r.json()["route"] == "human_review"
    assert r.json()["reason_code"] == "OVER_LIMIT"


def test_ac1_exactly_500_is_auto(client):
    r = client.post("/triage", json=refund(500))
    assert r.json()["route"] == "auto_approve"


def test_ac1_small_refund_is_auto(client):
    r = client.post("/triage", json=refund(40))
    assert r.json()["route"] == "auto_approve"
    assert r.json()["reason_code"] == "UNDER_LIMIT"


# AC-2: IF order_id is missing, THEN the API SHALL return 400 with code MISSING_ORDER_ID.
def test_ac2_missing_order_id_is_400(client):
    r = client.post("/triage", json=refund(order_id=None))
    assert r.status_code == 400
    assert r.json()["code"] == "MISSING_ORDER_ID"


def test_ac2_empty_order_id_is_400(client):
    r = client.post("/triage", json=refund(order_id=""))
    assert r.status_code == 400
    assert r.json()["code"] == "MISSING_ORDER_ID"


# AC-3: IF the order doesn't exist, THEN the API SHALL return 404 with code ORDER_NOT_FOUND.
def test_ac3_unknown_order_is_404(client):
    r = client.post("/triage", json=refund(order_id="ORD-9999"))
    assert r.status_code == 404
    assert r.json()["code"] == "ORDER_NOT_FOUND"


# AC-4: WHEN a refund is in EUR or GBP, the API SHALL convert it to USD before the $500 check.
def test_ac4_eur_converted_before_limit(client):
    r = client.post("/triage", json=refund(480, currency="EUR"))  # about $518
    assert r.json()["route"] == "human_review"
    assert r.json()["amount_usd"] == 518.4


def test_ac4_gbp_converted_before_limit(client):
    r = client.post("/triage", json=refund(400, currency="GBP"))  # about $508
    assert r.json()["route"] == "human_review"
    assert r.json()["amount_usd"] == 508.0


def test_ac4_eur_under_limit_after_conversion(client):
    r = client.post("/triage", json=refund(450, currency="EUR"))  # about $486
    assert r.json()["route"] == "auto_approve"


# AC-6: IF the Orders API takes over 2 s, THEN the API SHALL route to human_review
# with reason ORDERS_TIMEOUT.
def test_ac6_orders_timeout_goes_to_review(client):
    r = client.post("/triage", json=refund(40, order_id="ORD-SLOW"))
    assert r.status_code == 200
    assert r.json()["route"] == "human_review"
    assert r.json()["reason_code"] == "ORDERS_TIMEOUT"


# AC-7: WHEN the customer's account is flagged, the API SHALL route to human_review
# with reason FLAGGED_ACCOUNT, whatever the amount.
def test_ac7_flagged_account_goes_to_review(client):
    r = client.post("/triage", json=refund(40, order_id="ORD-2002"))
    assert r.json()["route"] == "human_review"
    assert r.json()["reason_code"] == "FLAGGED_ACCOUNT"


def test_ac7_flagged_over_limit_is_still_flagged(client):
    r = client.post("/triage", json=refund(620, order_id="ORD-2002"))
    assert r.json()["route"] == "human_review"
    assert r.json()["reason_code"] == "FLAGGED_ACCOUNT"
