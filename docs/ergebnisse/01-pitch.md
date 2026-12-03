# Schritt 1: Pitch, Zeitbudget, Go/No-Go (03.12.2026)

## Problem zuerst
| Zielgruppe | Problem |
|---|---|
| Ich als Tourengeher | Wetter- und Schneeverlauf ausgewählter Tiroler Stationen an einem Ort sehen, zur Orientierung (kein Warndienst, der amtliche Lawinenlagebericht gilt). |
| Ich als Lernender | Kubernetes und Observability verstehen und vor allem KI-generierten Code reviewen lernen. |
| Leser meiner Bewerbung (Entwickler aus Dynatrace R&D) | Soll erkennen: Ich verstehe, was bei einem Ausfall passiert, woher man es weiß, und wie gut eine KI die Ursache findet. Er soll README mit Architekturbild, Demo, Trefferquote und Review-Protokoll sehen können. |

## Pitch
**BergVision** ist eine kleine Kubernetes-Plattform, die Tiroler Wetterdaten von GeoSphere sammelt, speichert und in Grafana zeigt. Sie überwacht sich selbst, und ein lokaler KI-Agent sucht die Ursache gezielt ausgelöster Störungen. Ich messe, wie oft er richtig liegt.

## Vorhandene Alternativen
| Bereich | Was es gibt | Was mein Projekt anders macht |
|---|---|---|
| Lawinen | Euregio-Lawinenreport, Lawinenwarndienst Tirol | Nichts, bewusst Nicht-Ziel. |
| Wetter und Schnee | GeoSphere-Karten, bergfex, Windy, LWD-Stationsdaten | Kaum Mehrwert; nur eigene Stationsauswahl und Verläufe an einem Ort. |
| Observability | Dynatrace, Datadog, Prometheus mit Alertmanager | Kein Produkt, ein Lernmodell. |
| KI-Ursachensuche | Open-Source-Werkzeuge wie k8sgpt, HolmesGPT (aus dem Gedächtnis, nicht geprüft) | Trefferquote wird gemessen, Aussagen werden gegen Daten geprüft, Review-Prozess ist dokumentiert. |

**Ehrliche Einordnung:** Besonders ist nicht das Produkt, sondern die Messung und der Prozess.

## Die 3 stärksten Einwände
1. **Zeit knapp:** Schätzung 100 bis 140 h plus Prozessaufwand, verfügbar rund 150 h bis Sommer 2027. Etappe 3 ist unsicher. Gegenmaßnahme: Budget und Abbruchregel unten.
2. **Trefferquote wenig aussagekräftig:** 5 selbstgebaute Szenarien mit bekannter Ursache laden zu Zuschnitt auf den Agenten ein. Gegenmaßnahme: Szenarien festlegen und aufschreiben, bevor der Agent gebaut wird; jedes Szenario mehrmals laufen lassen; Grenzen offen berichten.
3. **Schneedaten evtl. dünn:** Anzahl Tiroler TAWES-Stationen mit Schneehöhe ist ungeprüft. Gegenmaßnahme: früher Test (siehe `01-annahmen.md`); der Tourengeher-Teil dient nur der Orientierung.

## Zeitbudget (in Stunden, nicht in Wochen)
Meine Zeit pro Woche schwankt, deshalb zählen nur die tatsächlich gearbeiteten Stunden (Stundenlog, getrennt nach Bauen und Prozess). Verfügbar bis Ende Juni 2027: etwa 30 Wochen × 5 h ≈ 150 h.

| Etappe | Budget | Verlängerung |
|---|---|---|
| 1 Plattform läuft (inkl. Planungsschritte 1 bis 6) | 55 h | einmalig + 10 h (≈ 2 Wochen) |
| 2 Ausfälle sind sichtbar | 40 h | einmalig + 10 h |
| 3 Agent mit Trefferquote | 30 h | einmalig + 10 h |
| Abschlussdoku | 10 h | – |
| Puffer | 15 h | – |

## Abbruchregel
- Etappenbudget aufgebraucht → einmal um 10 h verlängern.
- Auch die Verlängerung aufgebraucht → aus der Streichliste kürzen und die Etappe abschließen.
- Etappe 1 braucht inklusive Verlängerung mehr als 65 h → Etappe 3 entfällt, Etappe 2 ist der Endpunkt.

**Streichliste (in dieser Reihenfolge):**
- Etappe 1: Schnee nur bei ausreichenden Daten; ein einziges Dashboard; API nur mit einem Endpunkt.
- Etappe 2: eine statt zwei Anomalieregeln; 3 statt 5 Chaos-Szenarien.
- Etappe 3: ein Werkzeug weniger (Pod-Status); weniger Läufe pro Szenario.

## No-Gos
- Keine Lawinenwarnung oder eigene Gefahrenbeurteilung.
- Kein Cloud-Betrieb.
- Kein Agent, der am System etwas ändert.
- Keine weiteren Datenquellen (LWD, Euregio, Hydro Online).
- Kein Helm/Kustomize, kein eigener Controller oder CRD.

## Go/No-Go (von mir entschieden am 03.12.2026)
| Stufe | Entscheidung | Bedingung |
|---|---|---|
| Stufe 1 Berg-Datenplattform | **Go** | allein vorzeigbar; fehlende Schneedaten verkleinern, verhindern aber nicht |
| Stufe 2, Etappe 2 (Ausfälle sichtbar) | **Go** | Kerngebiet von Dynatrace, überschaubares Risiko |
| Stufe 2, Etappe 3 (Agent) | **bedingtes Go** | nur wenn am Ende von Etappe 1 der Ollama-Test besteht und das Budget passt |
