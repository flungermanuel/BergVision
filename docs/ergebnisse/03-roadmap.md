# Schritt 3: Roadmap (05.12.2026)

## Was steht hier und wozu?
- **Roadmap:** welche Scheibe in welcher Woche gebaut wird, bis Ende Juni 2027.
- **Meilenstein:** ein Datum mit einer Prüfung, die man mit Ja oder Nein beantworten kann.
- **Puffer:** Zeit, die bewusst nicht verplant ist. Sie fängt auf, was länger dauert als geschätzt.
- Fortschritt zählt nur an **lauffähiger Funktion** ("Grafana zeigt den Wert"), nie an Prozenten ("Modul 4 zu 70 % fertig").

Die Scheiben-IDs (1a, 2, 6b …) stehen in `03-backlog.md`, die Risiken (T1, O1 …) in `03-risiken.md`.

## 1 Zeitbudget
Zeitraum: 05.12.2026 bis 27.06.2027 (Woche 0 plus 29 Wochen, Montag bis Sonntag).

| Wochen | Stunden | Grund |
|---|---|---|
| W0 (05.–06.12.) | 2 | Schritt 3 |
| W4 (28.12.–03.01.) | 0 | über Silvester nicht zu Hause |
| W7 (18.–24.01.) | 2 | Prüfungsvorbereitung (Annahme) |
| W8, W9 (25.01.–07.02.) | 0 | Prüfungen |
| 25 übrige Wochen | je 5 | Schnitt laut Brief |
| **Summe** | **129 h** | |

**Annahmen, nicht bestätigt:** Die Weihnachtswoche (W3) hat volle 5 h. Die Abschlussarbeit steckt schon im Schnitt von 5 h. Stimmt das nicht, greift Risiko O1.

**Vergleich mit dem Brief:** Der Brief rechnet mit ≈ 150 h (Etappe 1 55 h, Etappe 2 40 h, Etappe 3 30 h, Doku 10 h, Puffer 15 h). Nach Abzug von Prüfungen und Silvester bleiben **129 h**. Das reicht nicht für alles.

## 2 Kürzungen (bestätigt am 05.12.2026)
| Vorschlag | Ersparnis | Begründung |
|---|---|---|
| **Etappe 3 nicht im Plan bis Juni.** Sie startet nur, wenn bei M2 Budget und Ollama-Test passen; sonst nach Juni oder gar nicht. | 30 h | Der Brief sagt schon "bedingtes Go Etappe 3" und "bis Sommer mindestens Etappe 2". Mit 129 h passen Etappe 1, 2 und Doku nur mit Puffer, wenn Etappe 3 draußen ist. |
| Schritte 4 bis 6 zusammen in einer Woche, höchstens 4 h | ca. 3 h | Offene Frage im Brief ("Planungsschritte kürzen?"); Planung erzeugt keine lauffähige Funktion. |
| Q-09 (Speicher ≤ 12 GB) nur beobachten, nicht als Anforderung beweisen | ca. 2 h | Erster Punkt der Cut-Liste für Etappe 2. Gemessen wird trotzdem (Risiko T1), nur ohne eigenen Beweis-Durchgang. |

## 3 Rechnung mit den Kürzungen
| Block | Geschätzt (nicht gemessen) |
|---|---|
| Etappe 1: Schritt 3 (2 h), Schritte 4–6 (4 h), MVP 1a–1h (37 h), Scheiben 2–5 und Ollama-Test (13 h) | 56 h |
| Etappe 2: Scheiben 6a–9b (seit 11.12.2026: 6b und 6c zusammen 8 h, E-28) | 37 h |
| Doku (README englisch, Architekturbild) | 7 h |
| **Verplant** | **100 h** |
| **Puffer** (129 − 100) | **29 h = 22 %** |

Der Puffer liegt in den Wochen W7, W17 (teilweise), W22, W28 (teilweise), W29 und im Spielraum innerhalb der Wochen.

**Ehrlich:** Etappe 1 liegt mit 56 h (dazu ca. 2 h aus Schritt 2 im Stundenlog) knapp über den 55 h des Briefs, aber unter der Grenze von 65 h. Alle Zahlen sind Schätzungen; die erste Messung ist das Stundenlog bei Entscheidungspunkt A.

## 4 Wochenplan
**Ein Ziel pro Woche.** Das Ziel ist immer eine vorführbare Funktion oder ein fertiger Planungsschritt.

| Woche | Datum (Mo) | Ziel | Scheibe |
|---|---|---|---|
| W0 | 05.12.2026 | Roadmap, Backlog, Risiken fertig | Schritt 3 |
| W1 | 07.12. | Planung fertig | Schritte 4–6 → **M0** |
| W2 | 14.12. | Cluster läuft | 1a |
| W3 | 21.12. | Sammler holt einen Wert im Pod | 1b |
| W4 | 28.12. | – (Silvester) | – |
| W5 | 04.01.2027 | Grafana läuft mit Hinweis und Namensnennung | 1c |
| W6 | 11.01. | Sammler schreibt per Service-Name in die Datenbank | 1d |
| W7 | 18.01. | Puffer, vor der Pause Notiz "wo stehe ich" | – |
| W8–W9 | 25.01.–07.02. | – (Prüfungen) | – |
| W10 | 08.02. | Konfiguration getrennt (Namespace, ConfigMap, Secret) | 1e → **Entscheidungspunkt A** |
| W11 | 15.02. | Daten überleben Neustart der Datenbank | 1f |
| W12 | 22.02. | Sammler läuft alle 10 Minuten | 1g |
| W13 | 01.03. | Temperaturverlauf 24 h in Grafana | 1h → **M1 MVP** |
| W14 | 08.03. | 4 Stationen, Wind, Stationsliste in Konfiguration | 2 |
| W15 | 15.03. | API mit einem Endpunkt | 4 |
| W16 | 22.03. | Aufbewahrung 90 Tage, Schneehöhe | 5, 3 |
| W17 | 29.03. | Ollama-Test, Stundenvergleich; Rest Puffer | → **M2 Etappe 1** |
| W18 | 05.04. | Ressourcen und Gesundheitsprüfungen | 6a |
| W19 | 12.04. | Prometheus läuft im Cluster | 6b (Teil 1) |
| W20 | 19.04. | Sammler-Metriken per OpenTelemetry in Prometheus | 6b (Teil 2) |
| W21 | 26.04. | Alarm "Station fehlt" | 7 |
| W22 | 03.05. | Puffer | – |
| W23 | 10.05. | Regel "unplausibler Sprung" | 8a |
| W24 | 17.05. | Anomalieerkennung gemessen | 8b |
| W25 | 24.05. | Chaos-Szenarien 1–3 | 9a |
| W26 | 31.05. | Chaos-Szenarien 4–5 | 9b → **M3 Etappe 2** |
| W27 | 07.06. | README englisch, Architekturbild | Doku |
| W28 | 14.06. | Demo-Ablauf aufschreiben; Rest Puffer | Doku |
| W29 | 21.06. | Puffer | → **M4 vorzeigbar** |

## 5 Meilensteine
| ID | Datum (spätestens) | Prüfung (ja/nein) |
|---|---|---|
| M0 Planung fertig | 13.12.2026 | Schritte 3 bis 6 stehen im Brief auf "erledigt". |
| A Entscheidungspunkt nach Teil A | 14.02.2027 | Module 1 bis 5 haben die Prüffragen bestanden. Stundenlog mit Plan verglichen (Soll bis W10: 2 + 4 + 23 = 29 h). **Ich entscheide:** voller Umfang, Cut-Liste anwenden oder Plan verschieben. |
| M1 MVP | 07.03.2027 | Für F-01 bis F-04, Q-01 bis Q-03, R-01 bis R-06 steht je ein Beweis im Review-Protokoll. Screenshot: Grafana zeigt 24 h Temperatur Obergurgl, Hinweis und Namensnennung ohne Scrollen. |
| M2 Etappe 1 | 04.04.2027 | Beweise für F-05, F-06, F-08, Q-04 (F-07, falls nicht gestrichen). Ollama-Test gemacht und notiert. Stunden Etappe 1 mit 55 h verglichen. **Ich entscheide** über Etappe 3 (Go nach Juni, Go statt Puffer, oder Streichen). |
| M3 Etappe 2 | 06.06.2027 | Beweise für F-09 bis F-12, F-20, F-21, Q-05, Q-06. Szenarien-Liste mit Datum im Git. |
| M4 vorzeigbar | 27.06.2027 | README (englisch) mit Architekturbild, Demo-Ablauf und Review-Protokoll; ein fremder Leser kann die Plattform nach README starten (selbst nachgespielt in einem frischen Cluster). |

**Wenn ein Meilenstein mehr als 2 Wochen zu spät ist:** Cut-Liste aus `02-scope.md` anwenden, nicht den nächsten Meilenstein verschieben.

## 6 Wochenrhythmus
- **Arbeit:** 2 bis 3 Blöcke pro Woche, je 1,5 bis 2 h. Jeder Block beginnt mit 5 Minuten `LERNSTAND.md` lesen.
- **Rückschau jeden Sonntag, 15 Minuten:**
  1. Stunden ins Stundenlog (Bauen oder Prozess).
  2. Wochenziel erreicht? Nur ja oder nein, gemessen an lauffähiger Funktion.
  3. Auslöser in `03-risiken.md` kurz prüfen: Ist einer eingetreten?
  4. Ziel der nächsten Woche aus dem Wochenplan bestätigen oder bewusst ändern.
- **Monatlich (erster Sonntag im Monat), 15 Minuten mehr:** Summe der Stunden mit dem Plan vergleichen; Anteil Prozess-Stunden prüfen (Risiko O3).
- **Vor jeder Pause** (W4, W7): Notiz in `LERNSTAND.md`, wo ich stehe und was als Nächstes kommt.
