# ADR 0005: Nur YAML-Dateien, kein Helm, kein Kustomize

- **Status:** angenommen
- **Datum:** 05.12.2026
- **Betrifft:** Nicht-Ziel im Brief (Abschnitt 8), Modul 9 gestrichen, QZ-1

## Kontext
Kubernetes-Objekte werden als YAML-Dateien beschrieben. Werkzeuge wie Helm (Vorlagen mit Platzhaltern, "Pakete") oder Kustomize (Grund-YAML plus Änderungen je Umgebung) helfen, wenn es viele Umgebungen oder viele ähnliche Dateien gibt.

## Möglichkeiten
| | Reine YAML-Dateien + `kubectl apply` | Helm | Kustomize |
|---|---|---|---|
| Was ich im Review sehe | genau das, was im Cluster landet | Vorlagen; das Ergebnis erst nach dem Rendern | Grund plus Änderungen; Ergebnis erst nach dem Zusammenbauen |
| Neues zu lernen | nichts | Vorlagensprache, Charts, Releases | Overlays, Patches |
| Nutzen bei uns | reicht für eine Umgebung | erst bei vielen Umgebungen | erst bei mehreren Umgebungen |

## Entscheidung
**Reine YAML-Dateien**, angewendet mit `kubectl apply`; vorher `kubectl diff` oder `kubectl apply --dry-run=server` (CLAUDE.md).

## Begründung
**In meinen Worten:** Nur YAML-Dateien (Entscheidung vom 05.12.2026; im Brief schon Nicht-Ziel).

Dazu (von der KI vorgeschlagen): Im Diff steht genau das, was im Cluster landet. Das passt zum Hauptziel Review (E-01) und zu QZ-1. Es gibt nur eine Umgebung (mein Laptop).

## Folgen
- Gleiche Werte (z. B. Namespace) stehen in mehreren Dateien; das nehme ich hin.
- Fertige Software, die nur als Helm-Chart angeboten wird, wird nicht genutzt. Prometheus und Grafana bauen wir aus eigenen, kleinen YAML-Dateien.
