import json
from pathlib import Path

import pytest

from bergvision.collector import temperature_lines

DATA = Path(__file__).parent / "daten"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def test_one_line_per_timestamp():
    response = load("tawes-historical-obergurgl-schnee-null.json")
    lines = temperature_lines(response, "11127")
    assert len(lines) == 7
    assert lines[0] == "2026-12-08T10:00+00:00 station=11127 TL=-3.4 °C"


def test_null_is_reported_as_missing_and_zero_stays_zero():
    response = load("tawes-historical-obergurgl-schnee-null.json")
    values = response["features"][0]["properties"]["parameters"]["TL"]["data"]
    values[0] = None
    values[1] = 0.0
    lines = temperature_lines(response, "11127")
    assert lines[0] == "2026-12-08T10:00+00:00 station=11127 TL=fehlend"
    assert lines[1] == "2026-12-08T10:10+00:00 station=11127 TL=0.0 °C"


def test_unknown_station_is_an_error():
    response = load("tawes-historical-obergurgl-schnee-null.json")
    with pytest.raises(ValueError):
        temperature_lines(response, "99999")


def test_value_list_of_wrong_length_is_an_error():
    response = load("tawes-historical-obergurgl-schnee-null.json")
    response["features"][0]["properties"]["parameters"]["TL"]["data"].pop()
    with pytest.raises(ValueError):
        temperature_lines(response, "11127")
