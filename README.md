# BergVision

Kleine Kubernetes-Plattform für Tiroler Wetter- und Schneedaten, die anschließend selbst überwacht wird. Ein Lernprojekt, noch im Aufbau: Bisher holt der Sammler als CronJob alle 10 Minuten die Temperatur der Station aus seiner ConfigMap (Obergurgl) und speichert sie in PostgreSQL. Alles läuft im Namespace `plattform`. Grafana läuft als Deployment und zeigt auf der Startseite die Pflichthinweise, den Temperaturverlauf der letzten 24 Stunden und das Alter des neuesten Werts; ab 30 Minuten wird es rot. Grafana darf in der Datenbank nur lesen. Die Datenbank läuft als StatefulSet mit eigenem Volume (Claim `daten-postgres-0`): Ihre Werte überstehen das Löschen des Pods, nicht aber das Löschen des Claims oder des Clusters.

> **Kein Warndienst. Keine Lawinenwarnung. Es gilt der amtliche Lawinenlagebericht.**

## Befehle (PowerShell, im Projektordner)

Voraussetzungen: Docker Desktop, [uv](https://docs.astral.sh/uv/), kind, kubectl.

| Zweck | Befehl |
|---|---|
| Umgebung einrichten | `uv sync` |
| Tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Formatieren | `uv run ruff format .` |
| Image bauen | `docker build -t bergvision-collector:0.4.0 .` |
| Cluster erstellen | `kind create cluster --config cluster/kind-config.yaml` |
| Image in den Cluster laden | `kind load docker-image bergvision-collector:0.4.0 --name bergvision` |
| Sammler-CronJob anlegen / Läufe ansehen | `kubectl apply -f k8s/collector-config.yaml -f k8s/collector-cronjob.yaml` / `kubectl get cronjob,jobs,pods -n plattform` |
| Log des letzten Laufs | `kubectl logs -n plattform -l app.kubernetes.io/name=collector --tail=20` |
| Sammler-CronJob entfernen | `kubectl delete -f k8s/collector-cronjob.yaml` |
| Cluster löschen | `kind delete cluster --name bergvision` |
| Secret-Scan | `docker run --rm -v "${PWD}:/repo:ro" ghcr.io/gitleaks/gitleaks:v8.30.0 git /repo --redact` |

## Namespace

Alle Objekte liegen im Namespace `plattform`. Er muss zuerst angelegt werden:

```powershell
kubectl apply -f k8s/namespace.yaml
```

Welche Secrets die Plattform braucht, zeigt [k8s/beispiele/secrets-beispiel.yaml](k8s/beispiele/secrets-beispiel.yaml). Diese Datei nicht anwenden: Sie würde echte Passwörter durch `bitte-ersetzen` ersetzen.

## Datenbank

Läuft vor dem Sammler-Pod. Einmal ein eigenes Passwort als Secret anlegen (es steht nie im Git):

```powershell
kubectl create secret generic postgres-zugang -n plattform --from-literal="password=$(Read-Host -MaskInput 'Neues Datenbank-Passwort')"
```

| Zweck | Befehl |
|---|---|
| Starten | `kubectl apply -f k8s/postgres-schema.yaml -f k8s/postgres.yaml` |
| Werte zählen | `kubectl exec -n plattform postgres-0 -- psql -U bergvision -d bergvision -c "SELECT count(*) FROM measurement;"` |
| Entfernen (Werte bleiben im Claim) | `kubectl delete -f k8s/postgres.yaml -f k8s/postgres-schema.yaml` |
| Werte endgültig löschen | `kubectl delete pvc daten-postgres-0 -n plattform` |

### Leserolle für Grafana

Grafana liest mit dem eigenen Benutzer `grafana_leser`, der nichts ändern darf. Zuerst das Passwort als Secret anlegen:

```powershell
kubectl create secret generic grafana-datenbank -n plattform --from-literal="password=$(Read-Host -MaskInput 'Neues Passwort für grafana_leser')"
```

Nur bei einer Datenbank, die es vor Scheibe 1h schon gab, die Rolle einmal nachtragen (bei einer leeren passiert das von selbst):

```powershell
kubectl exec -n plattform postgres-0 -- psql -U bergvision -d bergvision -f /docker-entrypoint-initdb.d/02-grafana-leser.sql
```

Dann dasselbe Passwort in der Datenbank setzen:

```powershell
kubectl exec -it -n plattform postgres-0 -- psql -U bergvision -d bergvision -c "\password grafana_leser"
```

## Grafana

Vor dem ersten Start einmal ein eigenes Admin-Passwort als Secret anlegen (es steht nie im Git):

```powershell
kubectl create secret generic grafana-admin -n plattform --from-literal="password=$(Read-Host -MaskInput 'Neues Grafana-Passwort')"
```

| Zweck | Befehl |
|---|---|
| Starten | `kubectl apply -f k8s/grafana-startseite.yaml -f k8s/grafana-datenquelle.yaml -f k8s/grafana.yaml` |
| Tunnel öffnen, dann `http://localhost:3000` | `kubectl port-forward -n plattform deployment/grafana 3000:3000` |
| Entfernen | `kubectl delete -f k8s/grafana.yaml -f k8s/grafana-datenquelle.yaml -f k8s/grafana-startseite.yaml` |

Der Pod zeigt schon `1/1`, bevor Grafana Verbindungen annimmt. Bricht der Tunnel mit `connection refused` ab, etwa eine halbe Minute warten.

## Lizenzen

- **Code:** MIT, siehe [LICENSE](LICENSE).
- **Daten:** Datenquelle: [GeoSphere Austria](https://data.hub.geosphere.at), Lizenz [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Das gilt auch für die Beispieldaten in `tests/daten/`.
