"""The routing rules. Every rule here traces to an acceptance criterion in SPEC.md."""

from app.fx import FxRates
from app.models import RefundRequest, TriageResult
from app.orders_client import OrdersClient, OrdersTimeout

REVIEW_LIMIT_USD = 500.0  # AC-1: refunds over this amount (after conversion) go to a person


class MissingOrderId(Exception):
    pass


def triage(request: RefundRequest, orders: OrdersClient, fx: FxRates) -> TriageResult:
    if not request.order_id:
        raise MissingOrderId()  # AC-2

    amount_usd = fx.to_usd(request.amount, request.currency)  # AC-4: convert first

    try:
        order = orders.get_order(request.order_id)  # AC-3: OrderNotFound propagates as 404
    except OrdersTimeout:
        return TriageResult(
            route="human_review", reason_code="ORDERS_TIMEOUT", amount_usd=amount_usd
        )  # AC-6

    if order.customer_flagged:
        return TriageResult(
            route="human_review", reason_code="FLAGGED_ACCOUNT", amount_usd=amount_usd
        )  # AC-7

    if amount_usd > REVIEW_LIMIT_USD:
        return TriageResult(route="human_review", reason_code="OVER_LIMIT", amount_usd=amount_usd)

    return TriageResult(route="auto_approve", reason_code="UNDER_LIMIT", amount_usd=amount_usd)
