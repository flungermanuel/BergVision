# Schritt 5: Traceability (08.12.2026)

## Was steht hier und wozu?
Jede Anforderung zeigt auf das Entwurfselement, das sie erfüllt (`docs/design.md`), auf die Scheibe, in der es gebaut wird (`03-backlog.md`), und auf den Beweis. So sehe ich beim Review: Fehlt etwas, oder baut die KI etwas ohne Anforderung?

## MVP-Anforderungen (Fertig-Kriterium: jede hat ein Entwurfselement)
| Anforderung | Entwurfselement (`design.md`) | Scheibe | Beweis |
|---|---|---|---|
| F-01 Abruf alle 10 min | S-1, S-2; Endpunkt `historical`, Fenster 60 min | 1b, 1g | Log: 6 Abrufe/h; `fetch_log` |
| F-02 unverändert speichern | Tabelle `measurement` (`numeric`, Abrufzeit über `fetch_id`), S-3 | 1d, 1g | 3 Stichproben gegen `tests/daten/` bzw. API |
| F-03 `null` als fehlend | S-5; `measurement.value` erlaubt `NULL` | 1b, 1d | Test mit `tawes-historical-obergurgl-schnee-null.json` |
| F-04 Verlauf 24 h | Panel P-2 | 1h | Screenshot + 3 Stichproben |
| Q-01 Datenalter ≤ 30 min | Panel P-3, Zustand "Daten veraltet" | 1h | 3 Stichproben |
| Q-02 Ausfall der Quelle (geändert, E-23) | S-2 Nachholen, S-6, S-7, `fetch_log` | 1g | Quelle 30 min weg: keine erfundenen Werte, `fetch_log` zeigt `error`, danach Werte nachgeholt |
| Q-03 Persistenz | Datenmodell in PostgreSQL mit Volume (Architektur) | 1f | Zählen, Pod löschen, zählen |
| R-01 Namensnennung | Panel P-1, API-Feld `attribution` | 1c, 1h, 4 | Screenshot |
| R-02 Hinweis kein Warndienst | Panel P-1 | 1c, 1h | Screenshot |
| R-03 Anfragelimit | S-1, S-2 (6/h), S-6 (kein Wiederholen) | 1b, 1g | `fetch_log` einer Stunde; Test mit 429 |
| R-04 nur GeoSphere | S-1 | 1b | Code-Suche nach Adressen |
| R-05 ein Node | – (Architektur, kein Detail-Design nötig) | 1a | `kubectl get nodes` |
| R-06 keine Zugangsdaten im Git | – (Architektur, B-01) | 1e | Diff-Review |

R-05 und R-06 brauchen kein Detail-Design; sie sind in Architektur und Bedrohungsmodell abgedeckt.

## Weitere Anforderungen (nach dem MVP)
| Anforderung | Entwurfselement | Scheibe |
|---|---|---|
| F-05 4 Stationen, TL + FF | S-1, Panel P-4 | 2 |
| F-06 Stationen per Konfiguration | S-8, Tabelle `station` | 1e, 2 |
| F-07 Schneehöhe | Panel P-6, `NULL` = "keine Daten" | 3 |
| F-08 API | `docs/api/openapi.yaml`, design.md Abschnitt 4 | 4 |
| Q-04 90 Tage | Aufbewahrung, Abschnitt 3 | 5 |
| F-12 Plattform-Metriken | A-03 | 6b |
| F-09, Q-05 Station fehlt | A-01, Anomalieregel "Ausgefallene Station" | 7 |
| F-11 nur Oberfläche | Abschnitt 7 | 7 |
| F-10 Sprung | A-02, Tabelle `quality_flag` | 8a |
| Q-06 Erkennung messen | Abschnitt 8 | 8b |

Stufe 2 (F-20 bis F-23, Q-07 bis Q-09, R-07) wird nach Etappe 1 verfeinert und ist hier nicht entworfen.

## Bedrohungen, die das Design aufgreift
| Bedrohung | Entwurfselement |
|---|---|
| B-04 kaputte Antwort | S-4, `tawes-fehler-400-unbekannte-station.json` |
| B-05 Quelle hängt | S-6 (30 s Zeitgrenze) |
| B-06 SQL-Injection | S-9, Prüfregel `station_id`, API-Pattern |

## Abweichungen von der Architektur
Keine, die einen ADR braucht. Geprüft:
- Endpunkt `historical` statt `current`: Detail innerhalb von ADR 0003 (eine Anfrage pro Lauf bleibt). Entscheidung E-23.
- Vier Tabellen: Rohwerte bleiben in **einer** Tabelle (`measurement`), wie in Architektur Abschnitt 7; die anderen drei verlangt der Schritt-5-Prompt.
- `/healthz` in der API: kein neuer Dienst, gehört zu Modul 8.
