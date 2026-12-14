"""Storing a run. No network and no real database: a fake records the SQL calls."""

import io
import json
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from urllib.error import HTTPError

import psycopg
import pytest

from bergvision import collector

NOW = datetime(2026, 12, 8, 11, 7, 33, tzinfo=UTC)
SAMPLE = Path(__file__).parent / "daten" / "tawes-historical-obergurgl-schnee-null.json"


def load():
    return json.loads(SAMPLE.read_text(encoding="utf-8"), parse_float=Decimal)


def test_rows_keep_the_exact_value_and_null_stays_none():
    response = load()
    data = response["features"][0]["properties"]["parameters"]["TL"]["data"]
    data[1] = None
    rows = collector.measurement_rows(response, "11127")
    assert len(rows) == 7
    assert rows[0] == ("11127", "TL", "2026-12-08T10:00+00:00", Decimal("-3.4"), "°C")
    assert rows[1][3] is None


@pytest.mark.parametrize("bad", ["-3.4", True, float("nan")])
def test_a_value_that_is_not_a_number_is_rejected(bad):
    response = load()
    response["features"][0]["properties"]["parameters"]["TL"]["data"][0] = bad
    with pytest.raises(ValueError):
        collector.measurement_rows(response, "11127")


def test_successful_run_writes_one_log_entry_and_all_values(monkeypatch, database):
    monkeypatch.setattr(collector, "urlopen", lambda url, timeout: io.BytesIO(SAMPLE.read_bytes()))
    assert collector.main(NOW) == 0
    assert database.connections == 1  # one connection block = one transaction (S-4)
    [log] = database.calls("INSERT INTO fetch_log")
    assert log["status"] == "ok"
    assert len(database.calls("INSERT INTO measurement")) == 7


def test_failed_fetch_is_logged_in_the_database_without_values(monkeypatch, database):
    def fail(url, timeout):
        raise HTTPError(url, 500, "Server Error", None, None)

    monkeypatch.setattr(collector, "urlopen", fail)
    assert collector.main(NOW) == 1
    [log] = database.calls("INSERT INTO fetch_log")
    assert (log["status"], log["http_status"]) == ("error", 500)
    assert database.calls("INSERT INTO measurement") == []


def test_unreachable_database_fails_the_run_and_keeps_the_values_in_the_log(monkeypatch, capsys):
    def refuse(**kwargs):
        raise psycopg.OperationalError("connection refused")

    monkeypatch.setattr(psycopg, "connect", refuse)
    monkeypatch.setattr(collector, "urlopen", lambda url, timeout: io.BytesIO(SAMPLE.read_bytes()))
    assert collector.main(NOW) == 1
    output = capsys.readouterr().out
    assert "TL=-3.4 °C" in output
    assert "database" in output


def test_one_bad_value_stores_nothing_but_logs_the_run(monkeypatch, database):
    response = json.loads(SAMPLE.read_text(encoding="utf-8"))
    response["features"][0]["properties"]["parameters"]["TL"]["data"][4] = "n/a"
    body = json.dumps(response).encode("utf-8")
    monkeypatch.setattr(collector, "urlopen", lambda url, timeout: io.BytesIO(body))
    assert collector.main(NOW) == 1
    [log] = database.calls("INSERT INTO fetch_log")
    assert (log["status"], log["http_status"]) == ("error", 200)
    assert "not a number" in log["error"]
    assert database.calls("INSERT INTO measurement") == []


def test_station_is_added_before_its_values(monkeypatch, database):
    monkeypatch.setenv("STATION_NAME", "NAME FROM CONFIG")
    monkeypatch.setattr(collector, "urlopen", lambda url, timeout: io.BytesIO(SAMPLE.read_bytes()))
    assert collector.main(NOW) == 0
    assert database.calls("INSERT INTO station") == [("11127", "NAME FROM CONFIG")]
    statements = [sql.split()[2] for sql, _ in database.executed if sql.split()[0] == "INSERT"]
    assert statements.index("station") < statements.index("measurement")
