"""A trivial 'hello world' job used as a template for new scheduled jobs."""

from datetime import datetime, timezone


def run(name: str = "world") -> str:
    """Return a greeting stamped with the current UTC time."""
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return f"[{now}] hello, {name}!"
