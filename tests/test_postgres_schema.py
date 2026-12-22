import re
from pathlib import Path

SCHEMA = Path(__file__).parents[1] / "k8s" / "postgres-schema.yaml"


def test_grafana_role_may_only_read_the_tables_it_shows():
    # Grafana is open without a login, so its database user must not be able
    # to change anything.
    text = SCHEMA.read_text(encoding="utf-8")

    assert re.findall(r"GRANT .*;", text) == [
        "GRANT SELECT ON station, measurement TO grafana_leser;"
    ]


def test_grafana_role_has_no_password_in_git():
    text = SCHEMA.read_text(encoding="utf-8")

    assert "CREATE ROLE grafana_leser LOGIN;" in text
    assert not re.search(r"PASSWORD\s+'", text, re.IGNORECASE)
