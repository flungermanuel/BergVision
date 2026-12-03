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

## Review-Protokoll
Ein Eintrag pro Commit. Vorhersage wird **vor** dem Lesen des Diffs notiert.

| Datum, Commit | Absicht | Vorhersage | Umfang | Auffälliges | Beweis | Entscheidung (+Grund) |
|---|---|---|---|---|---|---|
| 03.12.2026, `2356360` | Projektbrief neu gliedern und verschlanken (Schritt 0) | keine notiert | 1 Datei, +129 / -80 | KI hat vorher nicht nach der Vorhersage gefragt; KI hat Inhalte selbst ergänzt (u. a. Nicht-Ziele, Erfolgskriterien); Schneedaten bei GeoSphere ungeprüft | Wortzahl 1.290 (unter 1.500), 11 Abschnitte, Statuszeile geprüft (von KI ausgeführt) | Übernommen: Ich will fertig werden, kein Endlosprojekt, und vor allem Review lernen |

*Eintrag zu `2356360` auf meine Bitte von der KI formuliert.*

## Mustertabelle (Auswertung nach je 10 Reviews)
| Fehlertyp | Wie oft | Wie gefunden | Neue Regel |
|---|---|---|---|
| | | | |
