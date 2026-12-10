"""The model gateway.

Every LLM call in this service must go through this module (routing, fallbacks, budgets
and tracing live here). The service makes no model calls yet; when it does, add them here,
never by calling a provider SDK directly from another module.
"""
