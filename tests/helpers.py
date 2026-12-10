from typing import Any


def refund(
    amount: float = 100.0,
    currency: str = "USD",
    order_id: str | None = "ORD-1001",
    reason: str = "damaged",
) -> dict[str, Any]:
    """Build a refund request body. refund(620) is a $620 refund on a normal order."""
    body: dict[str, Any] = {"amount": amount, "currency": currency, "reason": reason}
    if order_id is not None:
        body["order_id"] = order_id
    return body
