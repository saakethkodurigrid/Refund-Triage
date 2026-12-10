"""AC-5: The API SHALL respond within 800 ms for 95% of requests.

This runs against the fakes, so it measures our own code path, not the Orders API.
The load test against staging is in the release checklist.
"""

import time

from tests.helpers import refund


def test_ac5_p95_under_800ms(client):
    timings = []
    for i in range(100):
        start = time.perf_counter()
        client.post("/triage", json=refund(100 + i))
        timings.append(time.perf_counter() - start)
    timings.sort()
    p95 = timings[94]
    assert p95 < 0.8, f"p95 was {p95 * 1000:.0f} ms"
