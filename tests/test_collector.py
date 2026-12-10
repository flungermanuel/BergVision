from datetime import UTC, datetime

from bergvision.collector import log_line, main


def test_log_line_contains_utc_timestamp():
    now = datetime(2026, 12, 10, 13, 10, tzinfo=UTC)
    assert log_line(now) == "[2026-12-10T13:10:00+00:00] collector run finished (placeholder)"


def test_main_runs_once_and_succeeds(capsys):
    assert main() == 0
    output = capsys.readouterr().out
    assert output.count("collector run finished") == 1
