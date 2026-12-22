# Detail-Design BergVision (Schritt 5, 08.12.2026)

## Was steht hier und wozu?
Hier steht, **wie** die Teile innen aussehen: Tabellen, Sammler-Regeln, API, Dashboard, Alarme. Jeder Diff ab Scheibe 1b wird dagegen geprüft: "Passt das zum Design?" Jedes Element nennt seine Anforderungs-IDs (`docs/ergebnisse/02-anforderungen.md`). Gesamtübersicht: `docs/ergebnisse/05-traceability.md`.

**Tiefe:** Alles für das MVP (Scheiben 1a–1h) ausführlich. API, Alarme und Anomalieregeln (Scheiben 4, 7, 8a) knapp, aber vollständig (bestätigt 08.12.2026).

## 1 Die Quelle, wie sie wirklich antwortet
Geprüft am 08.12.2026 mit 5 Anfragen (Limit danach: 239 von 240/h frei). Antworten unverändert in `tests/daten/`:

| Datei | Was sie zeigt |
|---|---|
| `tawes-historical-4stationen-60min.json` | Normalfall: 4 Stationen, TL und FF, 6 Zeitpunkte, eine Anfrage |
| `tawes-historical-obergurgl-schnee-null.json` | `null`-Fall: Schneehöhe Obergurgl 1 h lang nur `null` (F-03) |
| `tawes-fehler-400-unbekannte-station.json` | Fehlerfall: HTTP 400, `{"detail": "..."}` (B-04) |
| `tawes-metadata-auszug.json` | Stationsname, Höhe, Einheiten; **Auszug** (4 Stationen, 3 Parameter), Felder unverändert |

**Beobachtete Struktur** (Endpunkt `GET /v1/station/historical/tawes-v1-10min?parameters=TL,FF&station_ids=…&start=…&end=…`):
- `timestamps`: eine gemeinsame Liste, UTC, Format `2026-12-08T13:10+00:00` (ohne Sekunden), 10-Minuten-Raster, Start und Ende **beide eingeschlossen**.
- `features[]`: je Station ein Eintrag; `properties.station` ist die ID als **Text** (`"11127"`).
- `properties.parameters.<NAME>`: `name` (deutsch), `unit` (`°C`, `m/s`, `cm`), `data` = Liste, gleich lang wie `timestamps`; fehlender Wert = `null`.
- Verzögerung: Um 14:03 UTC war der 14:00-Wert schon da, um 13:57 der 13:50-Wert (2 Stichproben, kein Beweis).

**Nicht gesehen, also nicht angenommen:** ob GeoSphere einen Wert später nachliefert oder korrigiert; Antwort bei 429 und 5xx (nur aus GEO-LIMIT bekannt).

## 2 Sammler-Regeln
| # | Regel | Anforderung |
|---|---|---|
| S-1 | Pro Lauf **eine** Anfrage an den Endpunkt `historical` für alle konfigurierten Stationen und Parameter, Zeitfenster **die letzten 60 Minuten** (gerundet auf volle 10 min). | F-01, F-05, R-03, R-04 |
| S-2 | Läufe alle 10 Minuten → 6 Anfragen/h (Limit R-03: ≤ 12). Jedes Fenster überlappt die vorigen; Werte, die bei einem Ausfall < 60 min fehlen, holt der nächste Lauf nach. | Q-02 (geändert, siehe E-23) |
| S-3 | Duplikate verhindert die Datenbank (Primärschlüssel, Abschnitt 3), der Sammler fügt mit `ON CONFLICT` ein. Ein gespeicherter Wert wird **nie** überschrieben; nur ein `NULL` darf später gefüllt werden, `fetch_id` zeigt dann auf den füllenden Lauf (E-31). | F-02 |
| S-4 | Antwort prüfen, bevor gespeichert wird: `timestamps` vorhanden, jede `data`-Liste gleich lang, `unit` vorhanden, Werte Zahl oder `null`. Sonst: Lauf `error`, **nichts** speichern (ein Lauf = eine Transaktion). | B-04, QZ-2 |
| S-5 | `null` → `NULL` in der Datenbank, nie 0. | F-03 |
| S-6 | HTTP-Fehler, 429, Zeitüberschreitung (Anfrage 30 s): Lauf `error`, kein zweiter Versuch im selben Lauf. | R-03, B-05 |
| S-7 | Jeder Lauf schreibt genau eine Zeile ins Abrufprotokoll (`fetch_log`), auch wenn er scheitert. | Q-02, R-03 |
| S-8 | Die Station (`STATION_ID`, `STATION_NAME`) kommt als Umgebungsvariable aus der ConfigMap `collector-config` (seit 1e); der Sammler legt eine neue Station in `station` an, eine vorhandene bleibt unverändert (E-33). Die Liste mehrerer Stationen folgt in Scheibe 2, der Parameter `TL` steht noch im Code. | F-06 |
| S-9 | Nur parametrisierte SQL-Abfragen. | B-06 |

**Grenze von S-3:** GeoSphere liefert Werte teils nach (belegt für 12.12. 18:10 UTC). Gefüllt wird nur, solange der Zeitpunkt noch im 60-Minuten-Fenster liegt. Korrigiert GeoSphere einen vorhandenen Wert, übernehmen wir das nicht.

## 3 Datenmodell (PostgreSQL 18)
Rohwert und Urteil sind getrennt: `measurement` enthält nur, was die Quelle geliefert hat. Urteile stehen in `quality_flag`. `measurement` ist weiterhin **die eine** Tabelle mit Rohwerten (Architektur Abschnitt 7); die anderen drei sind Verwaltung.

```mermaid
erDiagram
    station ||--o{ measurement : "hat"
    fetch_log ||--o{ measurement : "hat geliefert"
    measurement ||--o{ quality_flag : "kann haben"
```

### `station` (ab 1d)
| Spalte | Typ | Regel | Herkunft |
|---|---|---|---|
| `station_id` | `text` | Primärschlüssel, `CHECK (station_id ~ '^[0-9]{1,8}$')` | `properties.station` |
| `name` | `text` | nicht leer | Metadaten `name` |
| `altitude_m` | `numeric` | | Metadaten `altitude` |

*Text statt Zahl:* Die Quelle liefert Text. So wird nichts umgewandelt; die Prüfregel verhindert Unsinn (B-06).

### `fetch_log` (Abrufprotokoll, ab 1d)
| Spalte | Typ | Regel |
|---|---|---|
| `fetch_id` | `bigint` | Primärschlüssel, automatisch |
| `started_at`, `finished_at` | `timestamptz` | UTC |
| `window_start`, `window_end` | `timestamptz` | angefragtes Zeitfenster (S-1) |
| `status` | `text` | `CHECK (status IN ('ok','error'))` |
| `http_status` | `integer` | `NULL` bei Zeitüberschreitung |
| `error` | `text` | Kurzbeschreibung, nur bei `error` |
| `values_received`, `values_inserted` | `integer` | Werte in der Antwort / davon neu |

### `measurement` (Rohwerte, ab 1d)
| Spalte | Typ | Regel | Herkunft |
|---|---|---|---|
| `station_id` | `text` | Fremdschlüssel → `station` | `properties.station` |
| `parameter` | `text` | z. B. `TL`, `FF`, `SCHNEE` | Schlüssel in `parameters` |
| `measured_at` | `timestamptz` | UTC | `timestamps[i]` |
| `value` | `numeric` | **`NULL` erlaubt** = fehlend | `data[i]` |
| `unit` | `text` | nicht leer | `unit` |
| `source` | `text` | Standard `'geosphere/tawes-v1-10min'` | fest |
| `fetch_id` | `bigint` | Fremdschlüssel → `fetch_log`; daraus die Abrufzeit | Lauf |

- **Eindeutigkeit:** Primärschlüssel `(station_id, parameter, measured_at)`.
- *`numeric` statt Gleitkomma:* `2.5` bleibt exakt `2.5`; Stichproben müssen exakt stimmen (QZ-2).
- *Abrufzeit über `fetch_id`:* steht einmal pro Lauf, nicht in jeder Zeile (F-02: `fetch_log.started_at`).

### `quality_flag` (Urteile, ab 8a)
| Spalte | Typ | Regel |
|---|---|---|
| `station_id`, `parameter`, `measured_at` | wie oben | Fremdschlüssel → `measurement`, `ON DELETE CASCADE` |
| `rule` | `text` | z. B. `jump` |
| `detail` | `text` | z. B. `+8.0 °C in 10 min` |
| `flagged_at` | `timestamptz` | |

Primärschlüssel `(station_id, parameter, measured_at, rule)`. Fehlende Werte sind **kein** Flag: `NULL` sagt das schon.

**Aufbewahrung (Q-04, Scheibe 5):** täglich `DELETE` aus `measurement` und `fetch_log`, älter als 90 Tage; Flags verschwinden mit.

**Prüfung an echten Daten (Fertig-Kriterium):** Abschnitt 6.

## 4 API (Scheibe 4, F-08)
Vertrag: `docs/api/openapi.yaml`. Nur lesend (nur `GET`), kein Zugang von außen.

| Regel | Umsetzung |
|---|---|
| Ressourcennamen | Mehrzahl, englisch, Version vorne: `/v1/stations/{station_id}/measurements` |
| Zeitraum begrenzt | `from`/`to` optional; ohne Angabe die letzte Stunde (F-08); höchstens 7 Tage, sonst 400 |
| Eingaben geprüft | `station_id` nur Ziffern (B-06), `parameter` nur `TL`, `FF`, `SCHNEE` |
| Einheitliches Fehlerformat | immer `{"error": {"code": "...", "message": "..."}}`; Codes: `station_not_found` (404), `invalid_parameter` (400) |
| Namensnennung | jede Antwort enthält `attribution` (R-01, CC BY gilt auch für Weitergabe) |
| Fehlende Werte | `"value": null`, nie 0 (F-03) |

Dazu `GET /healthz` für Gesundheitsprüfungen (Modul 8). *Nicht gewünscht, aber nötig:* FastAPI liefert Eingabefehler sonst als 422 im eigenen Format; für das einheitliche Format braucht es eine kleine eigene Fehlerbehandlung.

## 5 Dashboard (Grafana, per Provisioning)
Eine Seite "BergVision". Zeiten gespeichert in UTC, angezeigt in Browser-Zeit.

| # | Panel | Frage, die es beantwortet | Daten | Ab | Anforderung |
|---|---|---|---|---|---|
| P-1 | Text, ganz oben | Was ist das und was nicht? | Fester Text (unten) | 1c | R-01, R-02 |
| P-2 | Zeitreihe Temperatur | Wie hat sich die Temperatur in den letzten 24 h entwickelt? | `measurement`, `TL`, 24 h, je Station eine Linie | 1h | F-04 |
| P-3 | Zahl "Alter neuester Wert" | Sind die Daten aktuell? | `now() - max(measured_at)` mit `value IS NOT NULL` | 1h | Q-01 |
| P-4 | Zeitreihe Wind | Wie windig war es? | `FF` | 2 | F-05 |
| P-5 | Tabelle letzter Läufe | Hat der Sammler zuletzt geklappt? | `fetch_log`, letzte 6 | 2 | Q-02 |
| P-6 | Zeitreihe Schneehöhe | Wie viel Schnee liegt? | `SCHNEE` | 3 | F-07 |

**Zustände:**
- **Keine Daten:** Grafana zeigt "Keine Daten" (eigener Text statt Standard), nie 0. `NULL` wird als **Lücke** gezeichnet (Linien nicht verbinden). Fehlen Zeilen ganz (Ausfall), reißt die Linie ab, sobald zwei Werte mehr als 15 min auseinanderliegen (ergänzt 22.12.2026).
- **Daten veraltet:** P-3 grün bis 30 min, rot darüber, Text "Daten veraltet" (Q-01).

**Text P-1** (ohne Scrollen sichtbar):
> **Kein Warndienst. Keine Lawinenwarnung. Es gilt der amtliche Lawinenlagebericht.**
> Datenquelle: GeoSphere Austria (data.hub.geosphere.at), Lizenz CC BY 4.0.

*R-01 Wortlaut:* Die Seite GEO-TAWES nennt am 08.12.2026 die Lizenz "Creative Commons Attribution 4.0 International", aber keinen vorgeschriebenen Wortlaut (Seitentext per Suche durchsucht, nicht vollständig gelesen). Daher Name, Adresse und Lizenz.

## 6 Prüfung des Datenmodells an echten Daten
Von Hand gegen die Dateien in `tests/daten/` abgeglichen (kein Code, keine Datenbank gelaufen):

| Prüfung | Ergebnis |
|---|---|
| Jede Spalte von `measurement` hat ein Feld in der Antwort (oder ist fest / aus dem Lauf) | ja (Tabelle Abschnitt 3, Spalte "Herkunft") |
| Station-ID ist Text aus Ziffern | ja: `"11127"` usw., passt zur Prüfregel |
| Zeitformat lässt sich als `timestamptz` speichern | `2026-12-08T13:10+00:00` ist ISO 8601 mit Zeitzone; in 1d mit PostgreSQL gespeichert (14.12.2026) |
| `null` vorhanden und als `NULL` speicherbar | ja: SCHNEE Obergurgl, 7 × `null` |
| Werte haben höchstens eine Nachkommastelle → `numeric` exakt | in allen 3 Antworten ja |
| Duplikate bei überlappenden Fenstern | beide Antworten enthalten Obergurgl TL, Fenster überlappen nicht; Doppelung erst in 1g bewiesen |
| Mengen: 4 Stationen × 3 Parameter × 6 Werte = 72 Werte je Antwort | weit unter 1 Mio. (GEO-LIMIT) |

## 7 Alarme (Scheiben 6b, 7, 8a)
Nur in der Oberfläche (F-11). Wo A-01 und A-02 laufen, wird in Scheibe 7 entschieden. *Hinweis:* Beide lesen PostgreSQL; Prometheus kann das ohne Zusatzdienst nicht, Grafana schon.

| ID | Alarm | Auslöser | Schwelle | Begründung | Was ich dann tue | Anforderung |
|---|---|---|---|---|---|---|
| A-01 | Station fehlt | Kein Wert `TL` mit `value IS NOT NULL` jünger als die Schwelle, je konfigurierter Station; Prüfung alle 5 min | 30 min | 3 verpasste Werte, nicht einer; Quelle braucht selbst einige Minuten (Abschnitt 1). Mit 5-min-Prüfung sichtbar nach 30–35 min | 1. P-5/`fetch_log`: Läufe `error`? → Logs des Sammlers (`kubectl logs`). 2. Läufe `ok`, aber Station `NULL` → Quelle liefert nicht, nichts zu reparieren, beobachten | F-09, Q-05 |
| A-02 | Unplausibler Sprung | Änderung zwischen zwei Werten derselben Station und desselben Parameters, die genau 10 min auseinander liegen und beide nicht `NULL` sind | TL: mehr als 5 °C in 10 min; SCHNEE: mehr als 30 cm in 1 h (bestätigt 08.12.2026) | Normal sind Zehntelgrade (Stichprobe: max. 0,5 °C in 10 min); Kössen 158 cm war ein echter Ausreißer | Wert im Dashboard ansehen, mit Nachbarstation vergleichen; bleibt gespeichert und markiert (B-04) | F-10 |
| A-03 | Sammler liefert nicht | Prometheus: Zeit seit letztem erfolgreichem Lauf | 40 min | Plattform-Sicht (QZ-4); unabhängig davon, ob die Quelle Werte hat | `kubectl get cronjob,jobs,pods`, dann Logs | F-12, QZ-4 |

## 8 Anomalieregeln (Scheibe 8a, gemessen in 8b)
Zuerst einfache Schwellen. Je Fehlertyp eine Regel:

| Fehlertyp | Regel | Ergebnis | Anforderung |
|---|---|---|---|
| Lücke | Wert `NULL` oder Zeitpunkt fehlt in einer Reihe | nur sichtbar als Lücke im Dashboard, **kein** Alarm (Obergurgl hat bei Schnee viele `null`); in 8b gezählt | F-03, Q-06 |
| Sprung | A-02 | Eintrag in `quality_flag` mit `rule = 'jump'` + Alarm. Wer den Eintrag schreibt (Sammler nach dem Speichern oder eigener Lauf), entscheidet 8a | F-10, Q-06 |
| Ausgefallene Station | A-01 | Alarm, kein Flag (es gibt ja keinen Wert) | F-09, Q-05 |

## 9 Offen
- Ort der Alarmregeln A-01, A-02 (Scheibe 7).
- Wer `quality_flag` schreibt (Scheibe 8a).
- Wie spät GeoSphere Werte nachliefert, ob auch nach mehr als 60 Minuten (S-3, prüfen in 8b).
