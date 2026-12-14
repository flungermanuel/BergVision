import io
from datetime import UTC, datetime
from email.message import Message
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit

import pytest

from bergvision import collector

NOW = datetime(2026, 12, 8, 11, 7, 33, tzinfo=UTC)
SAMPLE = Path(__file__).parent / "daten" / "tawes-historical-obergurgl-schnee-null.json"


@pytest.fixture
def source(monkeypatch, database):
    """Replace network and database: record every request, answer with `source.answer`."""

    class Source:
        def __init__(self):
            self.calls = []
            self.answer = SAMPLE.read_bytes()

        def urlopen(self, url, timeout):
            self.calls.append((url, timeout))
            if isinstance(self.answer, Exception):
                raise self.answer
            return io.BytesIO(self.answer)

    fake = Source()
    monkeypatch.setattr(collector, "urlopen", fake.urlopen)
    return fake


def test_url_asks_geosphere_for_the_last_60_minutes():
    url = urlsplit(collector.build_url("11127", NOW))
    assert url.scheme == "https"
    assert url.hostname == "dataset.api.hub.geosphere.at"
    assert url.path == "/v1/station/historical/tawes-v1-10min"
    assert parse_qs(url.query) == {
        "parameters": ["TL"],
        "station_ids": ["11127"],
        "start": ["2026-12-08T10:00+00:00"],
        "end": ["2026-12-08T11:00+00:00"],
    }


def test_successful_run_logs_the_values(source, capsys):
    assert collector.main(NOW) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 7
    assert lines[0] == "2026-12-08T10:00+00:00 station=11127 TL=-3.4 °C"
    assert [timeout for _, timeout in source.calls] == [30]


def test_429_fails_the_run_without_a_second_attempt(source, capsys):
    headers = Message()
    headers["ratelimit-reset"] = "120"
    source.answer = HTTPError("url", 429, "Too Many Requests", headers, None)
    assert collector.main(NOW) == 1
    assert len(source.calls) == 1
    output = capsys.readouterr().out
    assert "HTTP 429" in output
    assert "ratelimit-reset=120" in output


@pytest.mark.parametrize("answer", [TimeoutError("timed out"), b"<html>not json</html>"])
def test_timeout_or_unreadable_answer_fails_the_run(source, capsys, answer):
    source.answer = answer
    assert collector.main(NOW) == 1
    assert len(source.calls) == 1
    assert "collector run failed" in capsys.readouterr().out


def test_station_comes_from_the_environment(source, monkeypatch):
    monkeypatch.setenv("STATION_ID", "99999")
    collector.main(NOW)
    [(url, _)] = source.calls
    assert parse_qs(urlsplit(url).query)["station_ids"] == ["99999"]


@pytest.mark.parametrize(
    ("name", "value"),
    [("STATION_ID", ""), ("STATION_ID", "obergurgl"), ("STATION_NAME", "")],
)
def test_wrong_configuration_fails_without_a_request(source, monkeypatch, capsys, name, value):
    monkeypatch.setenv(name, value)
    assert collector.main(NOW) == 1
    assert source.calls == []
    assert "configuration" in capsys.readouterr().out
