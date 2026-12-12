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
