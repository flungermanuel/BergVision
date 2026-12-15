import re
from pathlib import Path

MANIFEST = Path(__file__).parents[1] / "k8s" / "postgres.yaml"


def test_database_runs_as_statefulset_with_its_own_claim():
    text = MANIFEST.read_text(encoding="utf-8")

    assert "kind: StatefulSet" in text
    assert "kind: Deployment" not in text
    assert "volumeClaimTemplates:" in text


def test_claim_is_mounted_where_postgres_18_keeps_its_data():
    # PostgreSQL 18 writes to PGDATA=/var/lib/postgresql/18/docker.
    # Mounted one level deeper (the old .../data path), the data would
    # silently stay inside the pod and be lost when the pod is deleted.
    text = MANIFEST.read_text(encoding="utf-8")

    assert re.search(r"- name: daten\n\s+mountPath: /var/lib/postgresql\n", text)
