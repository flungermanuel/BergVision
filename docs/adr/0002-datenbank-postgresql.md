# ADR 0002: Datenbank PostgreSQL 18

- **Status:** angenommen
- **Datum:** 05.12.2026
- **Betrifft:** F-02, F-03, F-04, F-08, Q-03, Q-04, QZ-1, QZ-2, Risiko T5

## Kontext
Der Sammler speichert Messwerte (Station, Parameter, Messzeit, Abrufzeit, Wert). Grafana und später die API lesen sie. Fehlende Werte müssen als fehlend erkennbar sein (F-03), die Daten müssen einen Pod-Neustart überstehen (Q-03), Aufbewahrung 90 Tage (Q-04). Menge: 4 Stationen × 3 Parameter × 144 Werte/Tag × 90 Tage ≈ 155.000 Zeilen, also sehr klein.

## Möglichkeiten (Doku geprüft am 05.12.2026)
| | PostgreSQL | TimescaleDB | InfluxDB 3 Core |
|---|---|---|---|
| Art | SQL-Datenbank | Erweiterung von PostgreSQL für Zeitreihen | Zeitreihen-Datenbank |
| Version | 19.0 (19.11.2026), 18.7 | 2.32.2 | 3.12 |
| Grafana | eingebaut, ohne Plugin | über die PostgreSQL-Datenquelle | eigene Datenquelle |
| Fehlende Werte | `NULL` | `NULL` | Feld fehlt |
| 90 Tage löschen | `DELETE` per CronJob | Aufbewahrungs-Regel; ob in der freien Lizenz, nicht bestätigt | nur beim Anlegen festlegbar, nicht änderbar |

## Entscheidung
**PostgreSQL 18**, Image fest versioniert (`postgres:18-alpine`, genaue Version beim Bau festlegen).

## Begründung
**In meinen Worten:** Ich nehme PostgreSQL, weil ich damit schon Berührungspunkte hatte.

Dazu (von der KI vorgeschlagen):
- Einfachste Variante: eine Tabelle, normales SQL, in Grafana eingebaut (QZ-1).
- `NULL` heißt eindeutig "fehlt" (QZ-2, F-03).
- Die Datenmenge braucht keine Spezial-Datenbank.
- Version 18 statt 19: 19.0 ist zwei Wochen alt, 18 hat schon 7 Fehlerbehebungs-Versionen.

## Folgen
- Aufbewahrung (Q-04) als eigener kleiner CronJob mit `DELETE` (Scheibe 5).
- Datenbank läuft ab Scheibe 1f als StatefulSet mit Volume.
- Ungemessen: RAM-Bedarf (Schätzung wenige hundert MB), Messung in 1f.
- Nachtrag 15.12.2026 (Scheibe 1f): gemessen mit `crictl stats` im Node 43 MB für den PostgreSQL-Container (leere Datenbank, 7 Werte), der ganze kind-Node laut `docker stats` 1,93 GiB. Daten liegen im Claim `daten-postgres-0` an `/var/lib/postgresql` (PostgreSQL 18: `PGDATA=/var/lib/postgresql/18/docker`).
- Ausweg: TimescaleDB lässt sich als Erweiterung nachrüsten, ohne die Datenbank zu wechseln.

## Quellen
- https://www.postgresql.org/support/versioning/
- https://github.com/docker-library/docs/blob/master/postgres/README.md (Kopie der Docker-Hub-Seite)
- https://grafana.com/docs/grafana/latest/datasources/postgres/
- https://docs.influxdata.com/influxdb3/core/reference/internals/data-retention/
- https://github.com/timescale/timescaledb
(alle abgerufen 05.12.2026)
