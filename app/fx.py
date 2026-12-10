"""Currency conversion (AC-4).

Rates come from Finance's daily feed (FX_FEED_URL). Never hard-code rates, and don't copy
the rate table in legacy/fx_old.py.
"""

import os
from typing import Protocol

import httpx

from app.models import Currency


class FxRates(Protocol):
    def to_usd(self, amount: float, currency: Currency) -> float: ...


class FinanceFeedRates:
    """Reads {"EUR": 1.08, "GBP": 1.27} style rates (USD per unit) from Finance's feed."""

    def __init__(self, feed_url: str | None = None) -> None:
        self.feed_url = feed_url or os.environ["FX_FEED_URL"]
        self._rates: dict[str, float] | None = None

    def _load(self) -> dict[str, float]:
        if self._rates is None:
            response = httpx.get(self.feed_url, timeout=2.0)
            response.raise_for_status()
            self._rates = {"USD": 1.0, **response.json()}
        return self._rates

    def to_usd(self, amount: float, currency: Currency) -> float:
        return round(amount * self._load()[currency], 2)
