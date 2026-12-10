# Review against SPEC.md · step 6

Reviewer: spec-reviewer subagent (fresh context, see .claude/agents/spec-reviewer.md).
Prompt: "Use the spec-reviewer subagent to review this branch against SPEC.md and
CHECKLIST.md. Report gaps that affect correctness. Skip style."

## Gaps found
1. AC-4: EUR conversion was tested, GBP was not.
   Fixed: added test_ac4_gbp_converted_before_limit.
2. AC-6: orders_client had a 2 s timeout but retried 3 times, so the worst case was 6 s.
   Fixed: one call, no retries (app/orders_client.py).

## Not acted on (style, out of scope)
- Suggested splitting triage.py into one function per rule. Skipped: 30 lines, easy to read.
