---
paths:
  - "app/models.py"
---
- These models are the public contract. Any change must be mirrored in docs/contract.md.
- Keep order_id optional: a missing order_id must return 400 MISSING_ORDER_ID (AC-2), not 422.
