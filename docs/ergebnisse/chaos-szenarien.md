# Chaos-Szenarien (Sammlung für Stufe 2)

Fehler aus den Bruch-Übungen, deren Ursache bekannt ist. Die 5 Szenarien für den Prüfstand werden später daraus gewählt (Scheiben 9a, 9b).

| Nr. | Fehler | Auslösen | Sichtbar an | Bekannte Ursache | Rückgängig | Gesehen |
|---|---|---|---|---|---|---|
| K-1 | Falsches Image | Pod mit `bergvision-collector:0.9.0` anlegen | `ImagePullBackOff`, keine Logs, Events `Failed to pull image` | Image-Tag existiert nicht | Pod löschen, `kubectl apply -f k8s/collector-pod.yaml` | 12.12.2026, Scheibe 1b |
