from fastapi import FastAPI

app = FastAPI(title="Refund Triage API")


@app.post("/triage")
def triage(req: dict):
    order_id = req["order_id"]
    amount = float(req["amount"])
    # Auto-approve standard refunds; flag very large ones for review
    if amount > 1000:
        return {"order_id": order_id, "route": "human_review", "reason": "large_amount"}
    return {"order_id": order_id, "route": "auto_approve", "reason": "standard"}
