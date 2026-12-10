# Plan · refund triage

Approved 11 Dec. Build one step per chat. Each step ends with its tests passing and its
CHECKLIST.md rows filled in.

1. Request and response models, matching docs/contract.md (AC-1 to AC-3)
2. Orders API client: one call, 2 s timeout, no retries (AC-3, AC-6)
3. FX conversion from Finance's feed (AC-4)
4. Routing rules and reason codes (AC-1, AC-6, AC-7)
5. Latency check against the fakes (AC-5)
6. Contract tests against docs/contract.md (added in review of this plan)

Cut from Claude's first draft:
- Redis cache for order lookups: not in SPEC.md, and it needs hosting the client didn't ask for.
- docker-compose changes: the client deploys with their own platform.
