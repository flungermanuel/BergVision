# Lernstand

## Rahmenbedingungen (02.12.2026)
- Betriebssystem: Windows 11 Home
- Zeit pro Woche: 5 Stunden

## Fortschritt
| Modul | Status | Unsicher bei | Wichtigste Entscheidung (1-2 Sätze) |
|---|---|---|---|
| 0 Container und Docker | erledigt (02.12.2026) | `-v`-Syntax (Quelle:Ziel), Image-Tag exakt tippen (`0.1` nicht `01`), Vorhersage vor dem Ausführen schreiben | Sammler wird als Image mit fester Version (`python:3.12-slim`, nie `latest`) gebaut. Daten gehören nie in den Container, sondern in ein Volume, weil Container beim Löschen alles verlieren. |

## Review-Protokoll
Format pro Commit: Absicht | Umfang | Auffälliges | Beweis | Entscheidung (+Grund)

(noch leer)
