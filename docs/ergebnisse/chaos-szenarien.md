# Chaos-Szenarien (Sammlung für Stufe 2)

Fehler aus den Bruch-Übungen, deren Ursache bekannt ist. Die 5 Szenarien für den Prüfstand werden später daraus gewählt (Scheiben 9a, 9b).

| Nr. | Fehler | Auslösen | Sichtbar an | Bekannte Ursache | Rückgängig | Gesehen |
|---|---|---|---|---|---|---|
| K-1 | Falsches Image | Pod mit `bergvision-collector:0.9.0` anlegen | `ImagePullBackOff`, keine Logs, Events `Failed to pull image` | Image-Tag existiert nicht | Pod löschen, `kubectl apply -f k8s/collector-pod.yaml` | 12.12.2026, Scheibe 1b |
| K-2 | Fehlende ConfigMap | `kubectl delete configmap grafana-startseite -n plattform`, dann Grafana-Pod löschen | Neuer Pod bleibt `ContainerCreating` (`0/1`), Events `FailedMount`; vor dem Pod-Löschen läuft die Seite weiter | Eingehängte ConfigMap existiert nicht | `kubectl apply -f k8s/grafana-startseite.yaml`, Pod startet von selbst | 12.12.2026, Scheibe 1c |
| K-3 | Fremder Pod mit dem Label der Datenbank | `kubectl run fremd --image=bergvision-collector:0.3.0 --labels=app=postgres -n plattform --command -- sleep 600` | Zwei Adressen in `kubectl get endpointslices`; erwartet (nicht ausprobiert): Sammler-Läufe scheitern manchmal mit `database: … Connection refused` | Service wählt nur nach Label | `kubectl delete pod fremd -n plattform` | 14.12.2026, Scheibe 1d (nur die 2 Adressen gesehen) |
| K-4 | Falsche Konfiguration: unbekannte Station | `STATION_ID: "99999"` in `k8s/collector-config.yaml`, anwenden, Sammler-Pod neu anlegen | Pod `Error`, Log `collector run failed: HTTP 400` (nennt die Station nicht), `fetch_log` mit `error`, keine neuen Werte | Station aus der ConfigMap gibt es bei GeoSphere nicht | `git restore k8s/collector-config.yaml`, anwenden, Pod neu anlegen | 14.12.2026, Scheibe 1e |
