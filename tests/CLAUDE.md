# Tests
- Never call the real Orders API or FX feed; use tests/fakes/orders.py.
- One test per acceptance criterion, named test_ac<n>_<what it checks>.
- Test both sides of every limit (for AC-1: $500 exactly, and just over).
- Assert the exact value (route, reason_code, status), never just that a key exists.
