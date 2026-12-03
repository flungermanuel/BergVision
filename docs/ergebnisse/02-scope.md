# Schritt 2: Scope, MVP, Cut-Liste, Definition of Done (03.12.2026)

## Was steht hier und wozu?
- **MVP:** die kleinste Version, die ich vorführen kann.
- **Scheiben:** Wir bauen nicht Schicht für Schicht (erst die ganze Datenbank, dann das ganze Dashboard), sondern in schmalen Stücken, die jeweils von der Quelle bis zum Bildschirm durchgehen. Jede Scheibe ist für sich vorführbar.
- **Nicht-Ziele:** was bewusst nicht gebaut wird.
- **Cut-Liste:** was zuerst gestrichen wird, wenn die Zeit knapp wird.
- **Definition of Done (DoD):** die Checkliste, ab wann eine Scheibe fertig ist.

Die IDs (F-01, Q-01, R-01 …) stehen in `02-anforderungen.md`.

## MVP (Scheibe 1)
**Eine Station (Vorschlag: OBERGURGL), nur Lufttemperatur, durchgehend von GeoSphere über die Datenbank bis Grafana, mit Hinweis "kein Warndienst" und Namensnennung. Die Daten überstehen einen Neustart der Datenbank.**

Gehört dazu: F-01, F-02, F-03, F-04, Q-01, Q-02, Q-03, R-01 bis R-06.
Gehört nicht dazu: API (F-08), mehrere Stationen, Wind, Schnee, Alarme.

Das MVP ist erst nach den Lernmodulen 1 bis 7 und dem Grafana-Teil von Modul 10 baubar, weil es Pod, Deployment, Service, Konfiguration, Speicher und CronJob braucht.

## Scheiben (Reihenfolge)
| Scheibe | Inhalt | Anforderungen | Etappe |
|---|---|---|---|
| 1 (MVP) | Eine Station, Temperatur, bis Grafana, persistent | F-01 bis F-04, Q-01 bis Q-03, R-01 bis R-06 | 1 |
| 2 | 3 bis 5 Stationen, Wind, Stationsliste in der Konfiguration | F-05, F-06 | 1 |
| 3 | Schneehöhe (nur wenn der Schneedaten-Test besteht) | F-07 | 1 |
| 4 | API mit einem Endpunkt | F-08 | 1 |
| 5 | Aufbewahrung 90 Tage | Q-04 | 1 |
| 6 | Plattform-Metriken in Prometheus | F-12, F-20 | 2 |
| 7 | Alarm "Station fehlt" | F-09, F-11, Q-05 | 2 |
| 8 | Alarm "unplausibler Sprung" und Messung der Anomalieerkennung | F-10, Q-06 | 2 |
| 9 | 5 Chaos-Szenarien, vor dem Agenten festgelegt | F-21, Q-09 | 2 |
| 10 | Agent und Prüfstand mit Trefferquote | F-22, F-23, Q-07, Q-08, R-07 | 3 |

## Nicht-Ziele
Aus dem Brief (Abschnitt 8) übernommen: keine Lawinenwarnung oder eigene Gefahrenbeurteilung, kein Cloud-Betrieb, kein Agent, der etwas ändert, keine weiteren Datenquellen, kein Helm/Kustomize, keine API von Hand (Modul 12), kein eigener Controller, kein eigener Telemetrie-Sammeldienst, kein Abhängigkeitsgraph, keine Traces vor Abschluss von Etappe 3.

Neu in Schritt 2:
- Keine Benachrichtigung nach außen (Mail, Messenger). Alarme nur in der Oberfläche.
- Keine Benutzerverwaltung und kein Login-Konzept über die Grafana-Grundeinstellung hinaus.
- Kein Zugang aus dem Internet; alles nur auf meinem Rechner.
- Keine Wettervorhersage, nur gemessene Werte.

## Cut-Liste (in dieser Reihenfolge streichen)
Grundlage ist die Streichliste aus `01-pitch.md`, ergänzt um die IDs:

| Etappe | Zuerst streichen | Dann | Dann |
|---|---|---|---|
| 1 | Schnee (F-07, Scheibe 3) | Aufbewahrung 90 Tage (Q-04, Scheibe 5) | API (F-08, Scheibe 4) |
| 2 | Speichermessung als Anforderung (Q-09, nur noch beobachten) | Regel "Sprung" (F-10, Q-06): nur eine Anomalieregel | 3 statt 5 Chaos-Szenarien (F-21) |
| 3 | Werkzeug "Pod-Status" (F-22) | weniger Läufe pro Szenario (Q-07, mindestens 3) | – |

**Nie gestrichen:** MVP (Scheibe 1), R-01, R-02, R-03, R-06, R-07 und das Review jedes Commits.

**Änderung gegenüber der Streichliste aus Schritt 1:** "API nur mit einem Endpunkt" ist jetzt schon der Normalfall (F-08). Gestrichen wird deshalb die ganze API. Neu auf der Liste: Aufbewahrung (Q-04) und Speichermessung (Q-09).

## Definition of Done
**Für eine Scheibe mit Code oder YAML.** Fertig ist sie, wenn alle Punkte erfüllt sind:
1. **Beweis:** Jedes Akzeptanzkriterium der zugehörigen IDs ist mit Test- oder Befehlsausgabe belegt, eingetragen im Review-Protokoll.
2. **Lint sauber:** Python ohne Befunde von einem Linter (Vorschlag: `ruff check`); YAML läuft fehlerfrei durch `kubectl apply --dry-run=server`. Die Werkzeuge werden in Schritt 4 oder 6 festgelegt.
3. **Läuft im lokalen Cluster:** Alle Pods der Scheibe sind `Running` oder `Completed`.
4. **Von mir geprüft:** Diff-Review nach `CLAUDE.md`, mit Vorhersage vor dem Lesen und Protokolleintrag.
5. **Von mir erklärt:** Ich kann in eigenen Worten sagen, was die Scheibe tut und warum; die Prüffragen des zugehörigen Moduls sind bestanden.
6. **Keine Zugangsdaten:** Der Diff enthält keine echten Secrets (R-06).
7. **Doku aktuell:** `LERNSTAND.md` und, wo betroffen, Brief und README nachgeführt.

**Für einen Planungs- oder Doku-Schritt** gelten die Punkte 4, 5 und 7 sowie die Fertig-Kriterien des Schritt-Prompts.

## Passt der Umfang zum Zeitbudget?
Etappe 1 hat 55 h, die Planungsschritte 1 bis 6 eingeschlossen.

| Block | Schätzung (nicht gemessen) |
|---|---|
| Planungsschritte 1 bis 6 (1 erledigt) | 8 bis 12 h |
| Module 1 bis 7 und Grafana-Teil von Modul 10, inkl. Scheibe 1 (MVP) | 30 bis 38 h |
| Scheiben 2 bis 5 | 6 bis 10 h |
| **Summe** | **44 bis 60 h** |

**Ergebnis:** Etappe 1 passt knapp ins Budget. Das obere Ende überschreitet die 55 h, liegt aber unter der Grenze von 65 h aus der Abbruchregel. Dann greift die Cut-Liste: Ohne Scheiben 3 bis 5 spart man etwa 4 bis 6 h. Das MVP selbst passt sicher ins Budget.

**Ehrlich:** Das sind Schätzungen, keine Messungen. **Es gibt noch kein Stundenlog.** Ohne Log lässt sich die Abbruchregel nicht anwenden. Vorschlag: ab sofort ein Stundenlog in `LERNSTAND.md` führen (Datum, Stunden, Bauen oder Prozess).

Etappe 2 (40 h, Scheiben 6 bis 9) und Etappe 3 (30 h, Scheibe 10) werden nach Etappe 1 neu geschätzt.
