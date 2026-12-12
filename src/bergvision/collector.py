"""Collector: fetch the air temperature of one station and write it to the log.

It runs once and exits, because the collector will run as a Kubernetes CronJob
(ADR 0003). Nothing is stored yet (slice 1d).
"""

import json
from datetime import UTC, datetime, timedelta
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

# The only data source (R-04)
BASE_URL = "https://dataset.api.hub.geosphere.at/v1/station/historical/tawes-v1-10min"
STATION_ID = "11127"  # Obergurgl
TIMEOUT_SECONDS = 30


def build_url(station_id: str, now: datetime) -> str:
    """Return the request URL for the last 60 minutes, rounded down to 10 minutes (S-1)."""
    end = now.replace(minute=now.minute - now.minute % 10, second=0, microsecond=0)
    start = end - timedelta(minutes=60)
    query = urlencode(
        {
            "parameters": "TL",
            "station_ids": station_id,
            "start": start.isoformat(timespec="minutes"),
            "end": end.isoformat(timespec="minutes"),
        }
    )
    return f"{BASE_URL}?{query}"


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


def main(now: datetime | None = None) -> int:
    """Run the collector once. Return the exit code (0 = success, 1 = failed).

    Exactly one request per run, also after an error (R-03): the next run tries again.
    """
    now = now or datetime.now(UTC)
    try:
        with urlopen(build_url(STATION_ID, now), timeout=TIMEOUT_SECONDS) as answer:
            lines = temperature_lines(json.load(answer), STATION_ID)
    except HTTPError as error:
        reason = f"HTTP {error.code}"
        if error.code == 429:
            reason += f", ratelimit-reset={error.headers.get('ratelimit-reset')}"
    # OSError: no connection or timeout; ValueError, KeyError: unexpected answer
    except (OSError, ValueError, KeyError) as error:
        reason = f"{type(error).__name__}: {error}"
    else:
        for line in lines:
            print(line, flush=True)
        return 0

    print(f"[{now.isoformat()}] collector run failed: {reason}", flush=True)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
