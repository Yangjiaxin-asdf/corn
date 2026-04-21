"""Heartbeat job: emits a counter-based liveness signal."""

from collections.abc import Iterator
from itertools import count

_counter: Iterator[int] = count(1)


def run() -> str:
    """Return the next heartbeat tick.

    Using a module-level counter lets tests observe monotonic output without
    depending on wall-clock time.
    """
    tick = next(_counter)
    return f"heartbeat tick={tick}"
