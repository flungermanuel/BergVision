"""Collector entry point.

Placeholder until slice 1b: it fetches nothing yet. It runs once and exits,
because the collector will run as a Kubernetes CronJob (ADR 0003).
"""

from datetime import UTC, datetime


def log_line(now: datetime) -> str:
    """Return the log line for one run at the given time."""
    return f"[{now.isoformat()}] collector run finished (placeholder)"


def temperature_lines(response: dict, station_id: str) -> list[str]:
    """Return one log line per timestamp with the air temperature of one station.

    A missing value (null) is reported as "fehlend", never as 0 (F-03).
    Raises ValueError or KeyError if the response does not have the expected shape.
    """
    for feature in response["features"]:
        if feature["properties"]["station"] == station_id:
            break
    else:
        raise ValueError(f"station {station_id} not in response")

    temperature = feature["properties"]["parameters"]["TL"]
    lines = []
    # strict=True: fail if there are not exactly as many values as timestamps
    for timestamp, value in zip(response["timestamps"], temperature["data"], strict=True):
        text = "fehlend" if value is None else f"{value} {temperature['unit']}"
        lines.append(f"{timestamp} station={station_id} TL={text}")
    return lines


def main() -> int:
    """Run the collector once. Return the exit code (0 = success)."""
    print(log_line(datetime.now(UTC)), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
