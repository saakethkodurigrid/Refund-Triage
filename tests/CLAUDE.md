# Tests
- Never call the real Orders API or FX feed; use tests/fakes/orders.py.
  To test the real clients (app/orders_client.py, app/fx.py), patch `httpx.get` with
  monkeypatch, as in tests/test_orders_client.py.
- One test per acceptance criterion, named test_ac<n>_<what it checks>.
  Shape checks against docs/contract.md live in tests/test_contract.py as test_contract_<…>.
- Test both sides of every limit (for AC-1: $500 exactly, and just over).
- Assert the exact value (route, reason_code, status), never just that a key exists.
