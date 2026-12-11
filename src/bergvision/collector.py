"""Collector entry point.

Placeholder until slice 1b: it fetches nothing yet. It runs once and exits,
because the collector will run as a Kubernetes CronJob (ADR 0003).
"""

from datetime import UTC, datetime


def log_line(now: datetime) -> str:
    """Return the log line for one run at the given time."""
    return f"[{now.isoformat()}] collector run finished (placeholder)"


def main() -> int:
    """Run the collector once. Return the exit code (0 = success)."""
    print(log_line(datetime.now(UTC)), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
