# API contract · refund triage

Agreed with Northwind's returns-portal team. Changes need their sign-off.

## POST /triage

Request:
```json
{ "order_id": "ORD-1001", "amount": 620.0, "currency": "USD", "reason": "damaged" }
```
`currency` is one of USD, EUR, GBP (default USD).

200 response:
```json
{ "route": "human_review", "reason_code": "OVER_LIMIT", "amount_usd": 620.0 }
```
`route` is `auto_approve` or `human_review`.
`reason_code` is one of `UNDER_LIMIT`, `OVER_LIMIT`, `ORDERS_TIMEOUT`, `FLAGGED_ACCOUNT`.

Errors:
| Status | Body | When |
|---|---|---|
| 400 | `{ "code": "MISSING_ORDER_ID" }` | order_id missing or empty |
| 404 | `{ "code": "ORDER_NOT_FOUND" }` | the Orders API has no such order |

## GET /health
200 `{ "status": "ok" }`
