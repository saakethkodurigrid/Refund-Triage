# API layer
- Every endpoint must match docs/contract.md. If you change a shape, update the contract in the same change and say so.
- Error bodies are `{"code": "<UPPER_SNAKE_CASE>"}`. Add new codes to the contract.
- Keep business rules in app/triage.py; routes only translate errors to status codes.
