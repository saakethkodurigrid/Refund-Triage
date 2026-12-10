"""Request and response shapes. These match docs/contract.md: change both together."""

from typing import Literal

from pydantic import BaseModel

Currency = Literal["USD", "EUR", "GBP"]
Route = Literal["auto_approve", "human_review"]


class RefundRequest(BaseModel):
    # Optional here on purpose: a missing order_id must return 400 MISSING_ORDER_ID (AC-2),
    # not FastAPI's default 422.
    order_id: str | None = None
    amount: float
    currency: Currency = "USD"
    reason: str = ""


class TriageResult(BaseModel):
    route: Route
    reason_code: str
    amount_usd: float


class Order(BaseModel):
    order_id: str
    customer_flagged: bool = False
