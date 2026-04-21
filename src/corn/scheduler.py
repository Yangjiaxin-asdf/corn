"""APScheduler wiring for corn jobs.

The scheduler is configured from a YAML file (see ``config/jobs.yaml``).
Each entry declares a job id, the target callable name, and a trigger.

Supported triggers:
    - ``interval``: runs every N seconds (field: ``seconds``).
    - ``cron``: standard cron expression via APScheduler's CronTrigger.
"""

from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger

from corn.jobs import JOBS

logger = logging.getLogger("corn.scheduler")


@dataclass
class JobSpec:
    id: str
    job: str
    trigger: str
    args: dict[str, Any]


def load_jobs(config_path: Path) -> list[JobSpec]:
    """Parse a YAML job config into JobSpec objects."""
    data = yaml.safe_load(config_path.read_text()) or {}
    specs: list[JobSpec] = []
    for entry in data.get("jobs", []):
        specs.append(
            JobSpec(
                id=entry["id"],
                job=entry["job"],
                trigger=entry["trigger"],
                args=entry.get("args", {}),
            )
        )
    return specs


def _resolve_callable(job_name: str) -> Callable[..., Any]:
    if job_name not in JOBS:
        raise KeyError(f"unknown job '{job_name}', known jobs: {sorted(JOBS)}")
    return JOBS[job_name]


def _build_trigger(spec: JobSpec):
    if spec.trigger == "interval":
        seconds = int(spec.args.get("seconds", 60))
        return IntervalTrigger(seconds=seconds)
    if spec.trigger == "cron":
        cron_args = {k: v for k, v in spec.args.items() if k != "seconds"}
        return CronTrigger(**cron_args)
    raise ValueError(f"unsupported trigger '{spec.trigger}' on job '{spec.id}'")


def _wrap(job_name: str, fn: Callable[..., Any]) -> Callable[[], None]:
    def _runner() -> None:
        try:
            result = fn()
        except Exception:
            logger.exception("job %s raised", job_name)
            return
        logger.info("job %s -> %s", job_name, result)

    return _runner


def build_scheduler(
    specs: list[JobSpec],
    *,
    blocking: bool = True,
) -> BackgroundScheduler | BlockingScheduler:
    """Build and register jobs on a scheduler instance (not yet started)."""
    scheduler: BackgroundScheduler | BlockingScheduler = (
        BlockingScheduler() if blocking else BackgroundScheduler()
    )
    for spec in specs:
        fn = _resolve_callable(spec.job)
        scheduler.add_job(
            _wrap(spec.job, fn),
            trigger=_build_trigger(spec),
            id=spec.id,
            name=spec.id,
            replace_existing=True,
        )
    return scheduler
