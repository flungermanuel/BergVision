import json
from pathlib import Path

START_PAGE = Path(__file__).parents[1] / "k8s" / "grafana-startseite.yaml"


def test_start_page_says_it_is_no_warning_service():
    text = START_PAGE.read_text(encoding="utf-8")

    assert "Kein Warndienst. Keine Lawinenwarnung." in text
    assert "Es gilt der amtliche Lawinenlagebericht." in text


def test_start_page_names_the_data_source_and_licence():
    text = START_PAGE.read_text(encoding="utf-8")

    assert "Datenquelle: GeoSphere Austria" in text
    assert "CC BY 4.0" in text


def load_panels():
    # The dashboard is JSON inside the YAML file, after the line "startseite.json: |".
    text = START_PAGE.read_text(encoding="utf-8")
    dashboard = json.loads(text.split("startseite.json: |", 1)[1])
    return dashboard, {panel["title"]: panel for panel in dashboard["panels"]}


def test_notices_stay_at_the_top():
    dashboard, _ = load_panels()

    first = min(dashboard["panels"], key=lambda panel: panel["gridPos"]["y"])
    assert "Kein Warndienst" in first["options"]["content"]


def test_temperature_curve_shows_24_hours_and_breaks_at_gaps():
    dashboard, panels = load_panels()
    panel = panels["Temperatur"]
    style = panel["fieldConfig"]["defaults"]["custom"]

    assert dashboard["time"] == {"from": "now-24h", "to": "now"}
    assert "parameter = 'TL'" in panel["targets"][0]["rawSql"]
    # A stored NULL and a missing row must both look like a gap.
    assert style["spanNulls"] is False
    assert style["insertNulls"] == 15 * 60 * 1000


def test_age_ignores_empty_values_and_turns_red_after_30_minutes():
    _, panels = load_panels()
    panel = panels["Datenalter"]

    assert "value IS NOT NULL" in panel["targets"][0]["rawSql"]
    assert panel["fieldConfig"]["defaults"]["thresholds"]["steps"] == [
        {"color": "green", "value": None},
        {"color": "red", "value": 30},
    ]
