# ADR 0004: API mit FastAPI

- **Status:** angenommen
- **Datum:** 05.12.2026
- **Betrifft:** F-08 (Soll, Scheibe 4, auf der Streichliste), QZ-1

## Kontext
Ein Endpunkt liefert die letzten Werte einer Station als JSON; unbekannte ID → 404. Grafana liest direkt aus der Datenbank, nicht über die API. Python ist meine sichere Sprache.

## Möglichkeiten (Versionen per PyPI-Schnittstelle, 05.12.2026)
| | FastAPI | Flask |
|---|---|---|
| Version | 0.165.2 (Python ≥ 3.11) | 3.1.3 (Python ≥ 3.9) |
| Stil | Typangaben prüfen Eingaben automatisch, Doku-Seite `/docs` entsteht von selbst | minimal, Prüfungen selbst schreiben |
| OpenTelemetry | `opentelemetry-instrumentation-fastapi` | `opentelemetry-instrumentation-flask` |
| Reife | unter 1.0, ändert sich häufiger | stabil 3.x |

Nicht gewählt: `http.server` aus der Standardbibliothek (zu viel eigene Technik, laut eigener Doku nicht für Produktion).

## Entscheidung
**FastAPI**, Version fest angegeben.

## Begründung
**In meinen Worten:** FastAPI passt, weil es ein modernes Framework ist und weniger Code braucht.

Dazu (von der KI vorgeschlagen):
- Prüfung der Stations-ID und 404 fast ohne eigenen Code.
- `/docs` im Browser als Beweis beim Review und in der Demo.

## Folgen
- Version fest pinnen, weil FastAPI unter 1.0 ist.
- Python im API-Image mindestens 3.11 (Sammler-Image nutzt laut Modul 0 schon `python:3.12-slim`).
- Ungeprüft in der Doku: automatische `/docs`-Seite (aus Erfahrung der KI); beim Bau in Scheibe 4 zeigen.
- Wird die API gestrichen (Cut-Liste Etappe 1), entfällt dieser ADR ohne Folgen für andere Teile.

## Quellen
- https://pypi.org/pypi/fastapi/json , https://pypi.org/pypi/flask/json (abgefragt 05.12.2026)
- https://github.com/open-telemetry/opentelemetry-python-contrib/tree/main/instrumentation
