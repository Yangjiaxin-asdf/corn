"""Command-line entry point for corn."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from corn.jobs import JOBS
from corn.scheduler import build_scheduler, load_jobs

DEFAULT_CONFIG = Path("config/jobs.yaml")


def _configure_logging(verbose: bool) -> None:
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


def _cmd_list(_args: argparse.Namespace) -> int:
    for name in sorted(JOBS):
        print(name)
    return 0


def _cmd_run(args: argparse.Namespace) -> int:
    if args.job not in JOBS:
        print(f"unknown job: {args.job}", file=sys.stderr)
        return 2
    result = JOBS[args.job]()
    print(result)
    return 0


def _cmd_schedule(args: argparse.Namespace) -> int:
    config_path = Path(args.config)
    if not config_path.exists():
        print(f"config file not found: {config_path}", file=sys.stderr)
        return 2
    specs = load_jobs(config_path)
    scheduler = build_scheduler(specs, blocking=True)
    logging.getLogger("corn.cli").info(
        "starting scheduler with %d job(s): %s",
        len(specs),
        ", ".join(s.id for s in specs),
    )
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown(wait=False)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="corn", description="Miscellaneous scheduled jobs.")
    parser.add_argument("-v", "--verbose", action="store_true")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="list registered jobs")
    p_list.set_defaults(func=_cmd_list)

    p_run = sub.add_parser("run", help="run a single job once and print its result")
    p_run.add_argument("job")
    p_run.set_defaults(func=_cmd_run)

    p_sched = sub.add_parser("schedule", help="start the scheduler using a YAML config")
    p_sched.add_argument("--config", default=str(DEFAULT_CONFIG))
    p_sched.set_defaults(func=_cmd_schedule)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    _configure_logging(args.verbose)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
