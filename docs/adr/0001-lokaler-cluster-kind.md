# ADR 0001: Lokaler Cluster mit kind

- **Status:** angenommen
- **Datum:** 05.12.2026
- **Betrifft:** R-05, QZ-1 (Verständlichkeit), QZ-5 (Sparsamkeit), Risiko T4

## Kontext
BergVision läuft auf einem Kubernetes-Cluster mit einem Node auf meinem Laptop (Windows 11, Docker Desktop, WSL 2). Ein Werkzeug muss den Node simulieren. Auf dem Rechner installiert und geprüft (05.12.2026): kind v0.33.0, k3d v5.9.0 (k3s v1.35.5), kubectl v1.36.1, Docker 29.9.2.

## Möglichkeiten
| | kind | k3d |
|---|---|---|
| Kubernetes im Node | volles Standard-Kubernetes | k3s (abgespeckt) |
| Mitgeliefert | fast nichts extra | Traefik (Ingress), ServiceLB, Local-Path-Speicher |
| RAM | mehr (nicht gemessen) | weniger (laut k3s-Doku "half the memory", nicht gemessen) |
| Herkunft | offizielles Projekt der Kubernetes-Community (SIG) | Community-Projekt, kein offizielles Rancher/SUSE-Produkt |

## Entscheidung
**kind.**

## Begründung
**In meinen Worten:** Ich nehme kind, weil es ein offizielles Kubernetes-Projekt ist und Standard-Kubernetes enthält.

Dazu (von der KI vorgeschlagen, von mir übernommen):
- Weniger mitgelieferte Teile: Alles, was im Cluster läuft, habe ich selbst angelegt und kann es erklären (QZ-1).
- Standard-Kubernetes, also näher an dem, was in Firmen läuft.
- Zugriff auf Grafana sowieso über `kubectl port-forward` (Scheibe 1c), Ingress wird nicht gebraucht.

## Folgen
- **Nachteil:** vermutlich mehr RAM als k3d. Messung in Scheibe 1f (`docker stats`).
- **Ungeprüft:** ob kind standardmäßig eine StorageClass für Volumes mitbringt. Prüfen in Scheibe 1a mit `kubectl get storageclass`.
- **Ausweg (T4):** Klappt kind nach 6 h in Scheibe 1a nicht, wechsle ich auf k3d (ist schon installiert); dann neuer ADR, der diesen ersetzt.

## Quellen
- KIND: https://kind.sigs.k8s.io/docs/user/quick-start/ (abgerufen 05.12.2026)
- https://k3d.io/stable/ , https://docs.k3s.io/ (abgerufen 05.12.2026)
