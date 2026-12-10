from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.deps import get_fx_rates, get_orders_client
from app.fx import FxRates
from app.models import RefundRequest, TriageResult
from app.orders_client import OrderNotFound, OrdersClient
from app.triage import MissingOrderId, triage

router = APIRouter()


@router.post("/triage", response_model=TriageResult)
def post_triage(
    request: RefundRequest,
    orders: Annotated[OrdersClient, Depends(get_orders_client)],
    fx: Annotated[FxRates, Depends(get_fx_rates)],
) -> TriageResult | JSONResponse:
    try:
        return triage(request, orders, fx)
    except MissingOrderId:
        return JSONResponse(status_code=400, content={"code": "MISSING_ORDER_ID"})
    except OrderNotFound:
        return JSONResponse(status_code=404, content={"code": "ORDER_NOT_FOUND"})
