# EARS patterns

Each acceptance criterion uses one pattern and contains a value a test can check.

| Pattern | Template | Example |
|---|---|---|
| Always (ubiquitous) | The <system> SHALL <response>. | The API SHALL respond within 800 ms for 95% of requests. |
| Event | WHEN <trigger>, the <system> SHALL <response>. | WHEN a refund exceeds $500, the API SHALL set route to human_review. |
| Unwanted | IF <condition>, THEN the <system> SHALL <response>. | IF order_id is missing, THEN the API SHALL return 400 with code MISSING_ORDER_ID. |
| State | WHILE <state>, the <system> SHALL <response>. | WHILE the Orders API is in maintenance, the API SHALL route all refunds to human_review. |
| Optional feature | WHERE <feature is present>, the <system> SHALL <response>. | WHERE the customer has a loyalty tier, the API SHALL use that tier's limit. |

Rewrite these words, they can't be tested: properly, quickly, user-friendly, robust, handle, support.
