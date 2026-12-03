# Lernstand

## Rahmenbedingungen (02.12.2026)
- Betriebssystem: Windows 11 Home
- Zeit pro Woche: 5 Stunden

## Fortschritt
| Modul | Status | Unsicher bei | Wichtigste Entscheidung (1-2 Sätze) |
|---|---|---|---|
| 0 Container und Docker | erledigt (02.12.2026) | `-v`-Syntax (Quelle:Ziel), Image-Tag exakt tippen (`0.1` nicht `01`), Vorhersage vor dem Ausführen schreiben | Sammler wird als Image mit fester Version (`python:3.12-slim`, nie `latest`) gebaut. Daten gehören nie in den Container, sondern in ein Volume, weil Container beim Löschen alles verlieren. |


## Arbeitsweise (ab 03.12.2026)
- **Hauptziel:** KI-geschriebenen Code reviewen und professionell mit KI arbeiten.
- **Umfang:** schlank, drei Etappen (`docs/project-brief.md`, Abschnitt 4). Gekürzt wird beim Bauen, nicht beim Review.
- **Pro Änderung:** Vorhersage → Diff lesen → Beweis prüfen → Entscheidung mit Grund → erst dann Commit (`REVIEW-TRAINING.md`).

## Projekt-Schritte
| Schritt | Status | Notiz |
|---|---|---|
| 2 Anforderungen und Scope | erledigt (03.12.2026) | MVP: Obergurgl, nur Temperatur, bis Grafana. Stationen für Scheiben 2 und 3: Obergurgl, Umhausen, Neustift/Milders, Seefeld. Nebenbei vorab verstanden (Module noch nicht abgeschlossen): Cluster, Soll gegen Ist, Pod wird neu gestartet, Daten überleben nur im Volume. |

## Stundenlog
Getrennt nach Bauen und Prozess (Planung, Review, Doku). Zählt für die Abbruchregel im Brief.

| Datum | Stunden | Art | Was |
|---|---|---|---|
| 03.12.2026 | ca. 2 | Prozess | Schritt 2: Anforderungen, Scope, Stationsprüfung; Erklärungen Scheiben, Cluster, Volume |

*Stunden für Modul 0 und Schritte 0 bis 1 wurden nicht erfasst.*

## Review-Protokoll
Ein Eintrag pro Commit. Vorhersage wird **vor** dem Lesen des Diffs notiert.

| Datum, Commit | Absicht | Vorhersage | Umfang | Auffälliges | Beweis | Entscheidung (+Grund) |
|---|---|---|---|---|---|---|
| 03.12.2026, `2356360` | Projektbrief neu gliedern und verschlanken (Schritt 0) | keine notiert | 1 Datei, +129 / -80 | KI hat vorher nicht nach der Vorhersage gefragt; KI hat Inhalte selbst ergänzt (u. a. Nicht-Ziele, Erfolgskriterien); Schneedaten bei GeoSphere ungeprüft | Wortzahl 1.290 (unter 1.500), 11 Abschnitte, Statuszeile geprüft (von KI ausgeführt) | Übernommen: Ich will fertig werden, kein Endlosprojekt, und vor allem Review lernen |
| 03.12.2026, `1eac781` | Idee schärfen: Pitch, Annahmen, Zeitbudget, Go/No-Go (Schritt 1) | "Ich muss meinen Zeitplan strikt einhalten, ca. jeden Wochentag 1 h." Halb richtig: verbindlicher ja, aber kein Tagesplan; übersehen habe ich Stundenlog und Prüfpunkte | 3 Dateien, +86 / -7 (2 neu, Brief geändert) | KI hat Streichliste selbst formuliert (nicht einzeln bestätigt); KI hat Leser-Zeile im Brief ergänzt; Alternativen k8sgpt/HolmesGPT nicht geprüft; 150 h ist Rechnung, keine Messung | Wortzahl Brief 1.443 (unter 1.500), `git diff --stat` geprüft (von KI ausgeführt) | Übernommen: Stundenbudget passt zu meiner schwankenden Zeit, und die Abbruchregel verhindert ein Endlosprojekt |
| 03.12.2026, `5e4abd6` | Anforderungen, Scope und MVP festlegen (Schritt 2) | "Ich weiß, welche Stationen genommen werden, welche Annahmen abgehakt sind, und kann falsche Werte mit einer Temperaturschwelle ausschließen." Halb richtig: Stationen wurden in Schritt 2 noch nicht festgelegt, Schwelle wird nur gefordert, nicht gebaut; übersehen habe ich, dass jeder Diff jetzt einen Maßstab hat (Anforderungs-ID, Akzeptanzkriterium) | 4 Dateien, +165 / -7 (2 neu, Brief und CLAUDE.md geändert) | KI hat Aussage zu Obergurgl auf eine Stichprobe von einem Zeitpunkt gestützt (später falsch); KI hat 4 Nicht-Ziele und die Cut-Liste selbst ergänzt; Sprung-Schwellen nur Vorschlag; Zeitbudget geschätzt, nicht gemessen; Wortlaut der Namensnennung nicht nachgelesen | Wortzahl Brief 1.461, `git diff --stat`, Anfragelimit per Doku und API-Header geprüft (von KI ausgeführt) | Übernommen, weil ich jetzt ein klares, kleines MVP habe und jede Anforderung prüfbar ist |
| 03.12.2026, `1e9620e` | Stationsauswahl nach 30-Tage-Datenprüfung korrigieren | keine notiert | 3 Dateien, +21 / -6 | Korrigiert einen Fehler der KI aus `5e4abd6` (Ein-Zeitpunkt-Stichprobe); KI hat Risiko im Brief umformuliert (überschneidet sich mit "Weitere"); F-05 und F-07 nicht angepasst | API-Abfrage 30 Tage, 51 Stationen, 440.742 Werte; Wortzahl Brief 1.485 (von KI ausgeführt) | Übernommen, weil ich jetzt ein klares, kleines MVP habe und jede Anforderung prüfbar ist |
| 03.12.2026, `33cd7e6` | Lernstand mit Schritt 2 und Stundenlog nachführen | keine notiert | 1 Datei, +14 | KI hat die 2 h als "Prozess" eingeordnet; Stunden vor dem 03.12. fehlen | `git diff --stat` (von KI ausgeführt) | Übernommen, weil ich jetzt ein klares, kleines MVP habe und jede Anforderung prüfbar ist |

*Einträge zu `2356360`, `1eac781`, `5e4abd6`, `1e9620e` und `33cd7e6` auf meine Bitte von der KI formuliert.*

## Mustertabelle (Auswertung nach je 10 Reviews)
| Fehlertyp | Wie oft | Wie gefunden | Neue Regel |
|---|---|---|---|
| | | | |
