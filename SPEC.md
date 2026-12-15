# Refund triage · SPEC

Source: docs/client-email.md, plus the interview on 11 Dec. Status: draft, waiting for Dana's sign-off.

## Goal
Route every refund request from the returns portal: small, normal refunds are approved
automatically; large or risky ones go to a returns agent.

## Users
- Returns agents: work the human-review queue.
- Customers: see the refund status in the returns portal (status page is out of scope here).

## Scope
- In: the `POST /triage` API, its reason codes, and the feed into the review queue.
- Out: paying the refund, fraud scoring, the customer status page.

## Assumptions (confirm with Dana)
- A1. The $500 limit applies after converting EUR and GBP to USD.
- A2. FX rates come from Finance's daily feed (FX_FEED_URL). We never hard-code rates.
- A3. A flagged account always goes to review, whatever the amount (from the interview).
- A4. "Live before the January sale" means production by 2 January, at up to 10,000 requests a day.

## Acceptance criteria
- AC-1. WHEN a refund exceeds $500, the API SHALL set route to human_review with reason OVER_LIMIT.
- AC-2. IF order_id is missing or empty, THEN the API SHALL return 400 with code MISSING_ORDER_ID.
- AC-3. IF the order doesn't exist, THEN the API SHALL return 404 with code ORDER_NOT_FOUND.
- AC-4. WHEN a refund is in EUR or GBP, the API SHALL convert it to USD at the FX feed's rate before the AC-1 check (e.g. €480 at a rate of 1.08 = $518.40, which goes to human_review).
- AC-5. The API SHALL respond within 800 ms for 95% of requests.
- AC-6. IF the Orders API takes over 2 s, THEN the API SHALL route to human_review with reason ORDERS_TIMEOUT.
- AC-7. WHEN the customer's account is flagged, the API SHALL route to human_review with reason FLAGGED_ACCOUNT.

## Non-functional
- No customer personal data in logs.
- Runs in Northwind's existing container platform.

## Open questions
- Q1. Do flagged accounts skip the queue entirely, or go to a separate fraud queue?
- Q2. Who changes the $500 limit, and how often?
- Q3. When the Orders API is down (5xx) or returns bad data, or Finance's FX feed is slow or
  down, should the refund go to human_review (like AC-6) or fail? Today the API returns 500.
  Related: is AC-6's 2 s a hard total deadline? The client's timeout is per phase, so a server
  that trickles bytes can take longer.
- Q4. Zero or negative amounts: today they are auto-approved (UNDER_LIMIT). Reject, review or allow?
- Q5. Invalid input (missing amount, a currency other than USD, EUR or GBP) returns FastAPI's
  422 body, which docs/contract.md doesn't list. Add it to the contract, or map it to a 400 code?
