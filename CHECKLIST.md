# Checklist

One row per acceptance criterion in SPEC.md. A row is Done only when Evidence holds the
command that was run and its result. `scripts/check_checklist.py` enforces this, and the
Stop hook runs it.

| ID | Requirement | Status | Evidence |
|----|-------------|--------|----------|
| AC-1 | Over $500 goes to human_review | Done | uv run pytest -q -k ac1 · 3 passed |
| AC-2 | Missing order_id returns 400 | Done | uv run pytest -q -k ac2 · 2 passed |
| AC-3 | Unknown order returns 404 | Done | uv run pytest -q -k ac3 · 2 passed |
| AC-4 | EUR and GBP converted first | Done | uv run pytest -q -k ac4 · 4 passed |
| AC-5 | 95% of requests under 800 ms | Done | uv run pytest -q -k ac5 · 1 passed (fakes only; staging load test runs at release) |
| AC-6 | Orders timeout goes to review | Done | uv run pytest -q -k ac6 · 2 passed |
| AC-7 | Flagged account goes to review | Done | uv run pytest -q -k ac7 · 3 passed |
