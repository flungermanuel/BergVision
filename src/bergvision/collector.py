"""Collector: fetch the air temperature of one station, log it and store it in PostgreSQL.

It runs once and exits, because the collector will run as a Kubernetes CronJob
(ADR 0003). The station comes from STATION_ID and STATION_NAME, the database
address and login from the usual PostgreSQL environment variables (PGHOST,
PGDATABASE, PGUSER, PGPASSWORD).
"""

import json
import math
import os
import re
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

import psycopg

# The only data source (R-04)
BASE_URL = "https://dataset.api.hub.geosphere.at/v1/station/historical/tawes-v1-10min"
TIMEOUT_SECONDS = 30
DATABASE_TIMEOUT_SECONDS = 10

# SQL only with placeholders, values are never pasted into the text (S-9)
INSERT_RUN = """
    INSERT INTO fetch_log
        (started_at, finished_at, window_start, window_end, status, http_status, error)
    VALUES (%(started_at)s, %(finished_at)s, %(window_start)s, %(window_end)s,
            %(status)s, %(http_status)s, %(error)s)
    RETURNING fetch_id
"""
# A new station from the configuration is added, a known one stays as it is (S-8)
INSERT_STATION = """
    INSERT INTO station (station_id, name) VALUES (%s, %s)
    ON CONFLICT (station_id) DO NOTHING
"""
# A stored NULL may be filled later; a stored value is never overwritten (S-3, E-31)
INSERT_VALUE = """
    INSERT INTO measurement (station_id, parameter, measured_at, value, unit, fetch_id)
    VALUES (%s, %s, %s, %s, %s, %s)
    ON CONFLICT (station_id, parameter, measured_at) DO UPDATE
        SET value = EXCLUDED.value, unit = EXCLUDED.unit, fetch_id = EXCLUDED.fetch_id
        WHERE measurement.value IS NULL AND EXCLUDED.value IS NOT NULL
"""
COUNT_RUN = "UPDATE fetch_log SET values_received = %s, values_inserted = %s WHERE fetch_id = %s"


def time_window(now: datetime) -> tuple[datetime, datetime]:
    """Return the last 60 minutes, rounded down to 10 minutes (S-1)."""
    end = now.replace(minute=now.minute - now.minute % 10, second=0, microsecond=0)
    return end - timedelta(minutes=60), end


def build_url(station_id: str, now: datetime) -> str:
    """Return the request URL for the time window."""
    start, end = time_window(now)
    query = urlencode(
        {
            "parameters": "TL",
            "station_ids": station_id,
            "start": start.isoformat(timespec="minutes"),
            "end": end.isoformat(timespec="minutes"),
        }
    )
    return f"{BASE_URL}?{query}"


def station_temperature(response: dict, station_id: str) -> dict:
    """Return the TL block (name, unit, data) of one station."""
    for feature in response["features"]:
        if feature["properties"]["station"] == station_id:
            return feature["properties"]["parameters"]["TL"]
    raise ValueError(f"station {station_id} not in response")


def measurement_rows(response: dict, station_id: str) -> list[tuple]:
    """Check the answer and return one database row per timestamp (S-4).

    A row is (station_id, parameter, measured_at, value, unit). Missing stays None (S-5).
    """
    temperature = station_temperature(response, station_id)
    unit = temperature["unit"]
    if not isinstance(unit, str) or not unit:
        raise ValueError("unit is missing")

    rows = []
    for timestamp, value in zip(response["timestamps"], temperature["data"], strict=True):
        # bool is a subclass of int in Python, so it needs its own check
        is_number = isinstance(value, int | float | Decimal) and not isinstance(value, bool)
        if value is not None and not (is_number and math.isfinite(value)):
            raise ValueError(f"not a number: {value!r}")
        rows.append((station_id, "TL", timestamp, value, unit))
    return rows


def temperature_lines(response: dict, station_id: str) -> list[str]:
    """Return one log line per timestamp with the air temperature of one station.

    A missing value (null) is reported as "fehlend", never as 0 (F-03).
    Raises ValueError or KeyError if the response does not have the expected shape.
    """
    temperature = station_temperature(response, station_id)
    lines = []
    # strict=True: fail if there are not exactly as many values as timestamps
    for timestamp, value in zip(response["timestamps"], temperature["data"], strict=True):
        text = "fehlend" if value is None else f"{value} {temperature['unit']}"
        lines.append(f"{timestamp} station={station_id} TL={text}")
    return lines


def save_run(run: dict, rows: list[tuple], station: tuple[str, str]) -> None:
    """Write the run, the station (id, name) and its values in one transaction."""
    # Leaving the "with" block commits; an error inside it rolls everything back
    with psycopg.connect(connect_timeout=DATABASE_TIMEOUT_SECONDS) as database:
        fetch_id = database.execute(INSERT_RUN, run).fetchone()[0]
        if rows:  # a failed run must not create a station, the ID may be a typo
            database.execute(INSERT_STATION, station)
        stored = 0
        for row in rows:
            stored += database.execute(INSERT_VALUE, (*row, fetch_id)).rowcount
        if run["status"] == "ok":
            database.execute(COUNT_RUN, (len(rows), stored, fetch_id))


def main(now: datetime | None = None) -> int:
    """Run the collector once. Return the exit code (0 = success, 1 = failed).

    Exactly one request per run, also after an error (R-03): the next run tries again.
    """
    now = now or datetime.now(UTC)
    station_id = os.environ.get("STATION_ID", "")
    station_name = os.environ.get("STATION_NAME", "")
    # Checked before the request: the ID ends up in the URL and in the database
    if not re.fullmatch(r"[0-9]{1,8}", station_id) or not station_name:
        print(
            f"[{now.isoformat()}] collector run failed: configuration: "
            f"STATION_ID={station_id!r} must be digits, STATION_NAME={station_name!r} not empty",
            flush=True,
        )
        return 1
    rows, lines, http_status, reason = [], [], None, None
    try:
        with urlopen(build_url(station_id, now), timeout=TIMEOUT_SECONDS) as answer:
            http_status = 200  # urlopen raises HTTPError for error codes
            # parse_float=Decimal keeps values exactly as delivered (-10.7 stays -10.7)
            response = json.load(answer, parse_float=Decimal)
        rows = measurement_rows(response, station_id)
        lines = temperature_lines(response, station_id)
    except HTTPError as error:
        http_status = error.code
        reason = f"HTTP {error.code}"
        if error.code == 429:
            reason += f", ratelimit-reset={error.headers.get('ratelimit-reset')}"
    # OSError: no connection or timeout; ValueError, KeyError: unexpected answer
    except (OSError, ValueError, KeyError) as error:
        reason = f"{type(error).__name__}: {error}"

    for line in lines:
        print(line, flush=True)
    if reason:
        rows = []  # never store half an answer (S-4)
        print(f"[{now.isoformat()}] collector run failed: {reason}", flush=True)

    window_start, window_end = time_window(now)
    run = {
        "started_at": now,
        "finished_at": datetime.now(UTC),
        "window_start": window_start,
        "window_end": window_end,
        "status": "error" if reason else "ok",
        "http_status": http_status,
        "error": reason,
    }
    try:
        # every run gets a log row, also a failed one (S-7)
        save_run(run, rows, (station_id, station_name))
    except psycopg.Error as error:
        print(f"[{now.isoformat()}] collector run failed: database: {error}", flush=True)
        return 1

    return 1 if reason else 0


if __name__ == "__main__":
    raise SystemExit(main())
