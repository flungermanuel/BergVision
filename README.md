# BergVision

Kleine Kubernetes-Plattform für Tiroler Wetter- und Schneedaten, die anschließend selbst überwacht wird. Ein Lernprojekt, noch im Aufbau: Bisher holt der Sammler als einzelner Pod einmal die Temperatur von Obergurgl und schreibt sie ins Log. Gespeichert wird noch nichts.

> **Kein Warndienst. Keine Lawinenwarnung. Es gilt der amtliche Lawinenlagebericht.**

## Befehle (PowerShell, im Projektordner)

Voraussetzungen: Docker Desktop, [uv](https://docs.astral.sh/uv/), kind, kubectl.

| Zweck | Befehl |
|---|---|
| Umgebung einrichten | `uv sync` |
| Tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Formatieren | `uv run ruff format .` |
| Image bauen | `docker build -t bergvision-collector:0.2.0 .` |
| Cluster erstellen | `kind create cluster --config cluster/kind-config.yaml` |
| Image in den Cluster laden | `kind load docker-image bergvision-collector:0.2.0 --name bergvision` |
| Sammler-Pod anlegen / Log lesen | `kubectl apply -f k8s/collector-pod.yaml` / `kubectl logs collector` |
| Sammler-Pod entfernen | `kubectl delete -f k8s/collector-pod.yaml` |
| Cluster löschen | `kind delete cluster --name bergvision` |
| Secret-Scan | `docker run --rm -v "${PWD}:/repo:ro" ghcr.io/gitleaks/gitleaks:v8.30.0 git /repo --redact` |

## Lizenzen

- **Code:** MIT, siehe [LICENSE](LICENSE).
- **Daten:** Datenquelle: [GeoSphere Austria](https://data.hub.geosphere.at), Lizenz [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Das gilt auch für die Beispieldaten in `tests/daten/`.
