"""Built-in job implementations.

Each job module exposes a ``run`` callable with the signature ``run() -> str``
so the scheduler can invoke it uniformly and log its return value.
"""

from corn.jobs import heartbeat, hello

JOBS = {
    "hello": hello.run,
    "heartbeat": heartbeat.run,
}

__all__ = ["JOBS", "hello", "heartbeat"]
