# Schritt 3: Backlog (05.12.2026)

## Was steht hier und wozu?
Das Backlog ist die geordnete Liste aller Scheiben. Oben steht, was zuerst gebaut wird.
- **Ordnung:** nach Wert und Risiko. Riskantes kommt früh, damit noch Zeit zum Ausweichen bleibt.
- **Scheibe:** geht von der Quelle bis zum Bildschirm (oder bis zu einem sichtbaren Beweis) und ist für sich vorführbar. Keine Scheibe dauert länger als eine Woche.
- **Aufwand:** Stunden inklusive Lernzeit (Erklärung, Bruch-Übung, Prüffragen) und Diff-Review. Geschätzt, nicht gemessen.
- **Risiko:** hoch / mittel / niedrig, dahinter die Risiko-ID aus `03-risiken.md`.
- **Woche:** aus `03-roadmap.md`.

**Änderung gegenüber `02-scope.md`:** Scheibe 1 (MVP) war rund 37 h groß, also etwa 7 Wochen. Sie ist jetzt in 8 Wochen-Scheiben 1a bis 1h geteilt (am 05.12.2026 bestätigt). Scheibe 6 ist in 6a und 6b geteilt (6c am 11.12.2026 in 6b aufgegangen, E-28), 8 in 8a und 8b, 9 in 9a und 9b, aus demselben Grund. Das MVP ist erst mit 1h vollständig; jede Teilscheibe davor ist trotzdem einzeln vorführbar.

## Backlog
| ID | Scheibe (vorführbar als …) | Anforderungen | Module | Risiko | Aufwand | Woche | Status |
|---|---|---|---|---|---|---|---|
| P3 | Roadmap, Backlog, Risiken | – | – | niedrig | 2 h | W0 | erledigt (05.12.2026) |
| P4-6 | Planungsschritte 4 bis 6, gekürzt | – | – | niedrig (O3) | 4 h | W1 | erledigt (11.12.2026) |
| 1a | Cluster mit einem Node läuft: `kubectl get nodes` zeigt genau einen Node | R-05 | 1 | **hoch** (T4) | 4 h | W2 | erledigt (12.12.2026) |
| 1b | Sammler-Image läuft einmal als Pod, holt die Temperatur von Obergurgl und schreibt sie ins Log; `null` wird als "fehlend" erkannt; bei 429 kein zweiter Versuch | F-01 (Abruf), F-03, R-03, R-04 | 2 (Modul 0 als Grundlage) | **hoch** (T2) | 5 h | W3 | erledigt (12.12.2026) |
| 1c | Grafana läuft als Deployment, per Port-Forward im Browser; Startseite zeigt Hinweis "kein Warndienst" und Namensnennung | R-01, R-02 | 3, 10 (Grafana-Teil) | mittel (T4) | 5 h | W5 | erledigt (12.12.2026) |
| 1d | Datenbank läuft (noch ohne Volume) hinter einem Service; Sammler-Pod schreibt einen Wert per Service-Name hinein; 3 Werte stimmen mit der API-Antwort | F-02 | 4 | **hoch** (T5) | 5 h | W6 | erledigt (14.12.2026) |
| 1e | Namespace `plattform`; Station als ConfigMap, Datenbank-Passwort als Secret (Beispielwert); keine Zugangsdaten im Git | R-06 | 5 | niedrig | 4 h | W10 | erledigt (14.12.2026) |
| 1f | Datenbank als StatefulSet mit Volume: Werte zählen, Pod löschen, gleiche Anzahl; dazu RAM mit `docker stats` notieren | Q-03 | 6 | mittel (T1) | 5 h | W11 | offen |
| 1g | Sammler als CronJob alle 10 Minuten: nach 60 min 6 Abrufe im Log; Quelle 30 min unerreichbar, Lücke statt erfundener Werte, danach wieder Werte | F-01, F-02, Q-02, R-03 | 7 | mittel (T2) | 5 h | W12 | offen |
| 1h | Grafana liest aus der Datenbank: Temperaturverlauf 24 h Obergurgl, neuester Wert ≤ 30 min alt → **MVP fertig** | F-04, Q-01, R-01, R-02 | 10 (Grafana-Teil) | mittel (T5) | 4 h | W13 | offen |
| 2 | 4 Stationen (Obergurgl, Umhausen, Neustift/Milders, Seefeld), Temperatur und Wind in einer Anfrage; Station hinzufügen nur per Konfiguration | F-05, F-06 | 5, 7 (Wiederholung) | niedrig | 3 h | W14 | offen |
| 4 | API mit einem Endpunkt: letzte Werte einer Station als JSON, unbekannte ID → 404 | F-08 | 3, 4 (Wiederholung) | mittel | 4 h | W15 | offen |
| 5 | Aufbewahrung 90 Tage | Q-04 | 6 (Wiederholung) | niedrig | 2 h | W16 | offen |
| 3 | Schneehöhe für die 4 Stationen; "keine Daten" statt 0 | F-07 | – | niedrig (T2) | 2 h | W16 | offen |
| OT | Ollama-Test: kleines Modell auf meinem Rechner, Antwortzeit und RAM notiert | (Vorbereitung Q-08) | – | **hoch** (T3) | 2 h | W17 | offen |
| 6a | Sammler und Datenbank haben Ressourcen-Grenzen und Gesundheitsprüfungen; Bruch: zu kleines Speicherlimit → OOMKilled sichtbar | (Grundlage F-12) | 8 | mittel | 5 h | W18 | offen |
| 6b | Prometheus läuft; Sammler meldet per OpenTelemetry Erfolg/Fehler und Zeit des letzten Erfolgs; Fehlerzähler steigt nach absichtlichem Fehler | F-12, F-20 | 10 (Prometheus-Teil), 14 | mittel (T1) | 8 h | W19–W20 | offen |
| 7 | Alarm "Station fehlt" in der Oberfläche, 30 bis 40 min nach dem letzten Wert | F-09, F-11, Q-05 | 11 | mittel | 5 h | W21 | offen |
| 8a | Regel "unplausibler Sprung": Testsprung +8 °C alarmiert, +3 °C nicht | F-10 | 11 | niedrig | 5 h | W23 | offen |
| 8b | Testdatensatz (≥ 10 Sprünge, ≥ 10 Lücken), Bericht "erkannt X von Y", Fehlalarme pro Woche | Q-06 | 11 | mittel | 5 h | W24 | offen |
| 9a | Szenarien-Liste mit Ursachen im Git; Szenarien 1 bis 3 als Skripte, auslösbar und rückgängig | F-21 | 15 | mittel | 5 h | W25 | offen |
| 9b | Szenarien 4 und 5; Speicher nur beobachtet (Q-09 gekürzt) | F-21, (Q-09) | 15 | niedrig | 4 h | W26 | offen |
| D | README englisch, Architekturbild, Demo-Ablauf | – | Abschluss | niedrig | 7 h | W27–W28 | offen |
| 10 | Agent und Prüfstand mit Trefferquote | F-22, F-23, Q-07, Q-08, R-07 | 16 | **hoch** (T3) | 30 h (Brief) | nicht im Plan bis Juni, Entscheidung bei M2 | offen |

## Warum diese Reihenfolge?
- **1a und 1b zuerst:** Ob kind/k3d unter Windows sauber läuft (T4) und ob die Quelle so liefert wie erwartet (T2), sind die größten Unbekannten am Anfang. Scheitert es, merke ich es in Woche 2 oder 3, nicht im März.
- **1c (Grafana) vor der Datenbank:** Hinweis und Namensnennung (R-01, R-02) dürfen nie gestrichen werden; so stehen sie früh und sicher.
- **1d mit Datenbank ohne Volume:** Dann zeigt 1f den Unterschied direkt: erst gehen Daten beim Löschen verloren, dann nicht.
- **Ollama-Test am Ende von Etappe 1:** So steht es im Brief (bedingtes Go). Er ist hoch riskant, aber billig (2 h) und entscheidet über Etappe 3.
- **Scheiben 2 bis 5 in der Reihenfolge der Cut-Liste von hinten:** Was zuerst gestrichen wird (Schnee), kommt zuletzt.

## Abdeckung der MVP-Anforderungen (Fertig-Kriterium)
| Anforderung | Scheibe |
|---|---|
| F-01 | 1b (ein Abruf), 1g (alle 10 min) |
| F-02 | 1d, 1g |
| F-03 | 1b |
| F-04 | 1h |
| Q-01 | 1h |
| Q-02 | 1g |
| Q-03 | 1f |
| R-01, R-02 | 1c, 1h |
| R-03 | 1b, 1g |
| R-04 | 1b |
| R-05 | 1a |
| R-06 | 1e, dazu in jedem Diff-Review |

Alle 13 MVP-Anforderungen stecken in mindestens einer Scheibe.
