# BergVision

Kleine Kubernetes-Plattform für Tiroler Wetter- und Schneedaten, die anschließend selbst überwacht wird. Ein Lernprojekt, noch im Aufbau: Bisher steht nur das Gerüst, es werden noch keine Daten geholt.

> **Kein Warndienst. Keine Lawinenwarnung. Es gilt der amtliche Lawinenlagebericht.**

## Befehle (PowerShell, im Projektordner)

Voraussetzungen: Docker Desktop, [uv](https://docs.astral.sh/uv/), kind, kubectl.

| Zweck | Befehl |
|---|---|
| Umgebung einrichten | `uv sync` |
| Tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Formatieren | `uv run ruff format .` |
| Image bauen | `docker build -t bergvision-collector:0.1.0 .` |
| Cluster erstellen | `kind create cluster --config cluster/kind-config.yaml` |
| Cluster löschen | `kind delete cluster --name bergvision` |
| Secret-Scan | `docker run --rm -v "${PWD}:/repo:ro" ghcr.io/gitleaks/gitleaks:v8.30.0 git /repo --redact` |

## Lizenzen

- **Code:** MIT, siehe [LICENSE](LICENSE).
- **Daten:** Datenquelle: [GeoSphere Austria](https://data.hub.geosphere.at), Lizenz [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Das gilt auch für die Beispieldaten in `tests/daten/`.
