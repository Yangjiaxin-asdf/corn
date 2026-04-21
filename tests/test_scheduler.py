from pathlib import Path

import pytest

from corn.scheduler import build_scheduler, load_jobs


def test_load_jobs_parses_config(tmp_path: Path):
    cfg = tmp_path / "jobs.yaml"
    cfg.write_text(
        """
jobs:
  - id: demo
    job: hello
    trigger: interval
    args:
      seconds: 1
""".strip()
    )
    specs = load_jobs(cfg)
    assert len(specs) == 1
    assert specs[0].id == "demo"
    assert specs[0].trigger == "interval"
    assert specs[0].args == {"seconds": 1}


def test_build_scheduler_registers_jobs(tmp_path: Path):
    cfg = tmp_path / "jobs.yaml"
    cfg.write_text(
        """
jobs:
  - id: demo-hello
    job: hello
    trigger: interval
    args:
      seconds: 1
  - id: demo-hb
    job: heartbeat
    trigger: interval
    args:
      seconds: 1
""".strip()
    )
    specs = load_jobs(cfg)
    scheduler = build_scheduler(specs, blocking=False)
    job_ids = {j.id for j in scheduler.get_jobs()}
    assert job_ids == {"demo-hello", "demo-hb"}


def test_build_scheduler_unknown_job_raises(tmp_path: Path):
    cfg = tmp_path / "jobs.yaml"
    cfg.write_text(
        """
jobs:
  - id: bad
    job: not-a-real-job
    trigger: interval
    args:
      seconds: 1
""".strip()
    )
    specs = load_jobs(cfg)
    with pytest.raises(KeyError):
        build_scheduler(specs, blocking=False)
