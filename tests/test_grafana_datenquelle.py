from pathlib import Path

K8S = Path(__file__).parents[1] / "k8s"


def test_grafana_logs_in_with_the_read_only_user():
    text = (K8S / "grafana-datenquelle.yaml").read_text(encoding="utf-8")

    assert "url: postgres:5432" in text
    assert "user: grafana_leser" in text


def test_data_source_password_comes_from_the_secret():
    data_source = (K8S / "grafana-datenquelle.yaml").read_text(encoding="utf-8")
    deployment = (K8S / "grafana.yaml").read_text(encoding="utf-8")

    assert "password: $BERGVISION_DB_PASSWORD" in data_source
    assert "name: BERGVISION_DB_PASSWORD" in deployment
    assert "name: grafana-datenbank" in deployment
