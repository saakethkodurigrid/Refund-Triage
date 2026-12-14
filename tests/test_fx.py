"""The real FX client (app/fx.py), with Finance's feed patched out.

AC-4 and assumption A2: rates come from Finance's feed, never hard-coded. The feed here uses
rates no real table would have, so a hard-coded rate (like legacy/fx_old.py's) fails the test.
"""

import httpx

from app.fx import FinanceFeedRates

FEED_URL = "https://finance.test/fx/daily.json"


def _feed(monkeypatch, rates):
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        return httpx.Response(200, json=rates, request=httpx.Request("GET", url))

    monkeypatch.setattr(httpx, "get", fake_get)
    return calls


# AC-4: WHEN a refund is in EUR or GBP, the API SHALL convert it to USD (at Finance's rate).
def test_ac4_feed_rates_are_used(monkeypatch):
    calls = _feed(monkeypatch, {"EUR": 2.0, "GBP": 3.0})
    fx = FinanceFeedRates(FEED_URL)

    assert fx.to_usd(100, "EUR") == 200.0
    assert fx.to_usd(100, "GBP") == 300.0
    assert fx.to_usd(100, "USD") == 100.0
    assert calls == [FEED_URL]  # read once, then reused
