# ADR 0003: Sammler als CronJob

- **Status:** angenommen
- **Datum:** 05.12.2026
- **Betrifft:** F-01, F-12, R-03, QZ-1, QZ-3, QZ-4

## Kontext
Der Sammler holt alle 10 Minuten einmal Daten von GeoSphere (höchstens 12 Anfragen pro Stunde, R-03) und speichert sie. Dazwischen hat er nichts zu tun.

## Möglichkeiten
| | CronJob (alle 10 min ein neuer Pod) | Deployment (ein Pod mit Schleife und Wartezeit) |
|---|---|---|
| Code | einmal holen, speichern, beenden | Schleife und Wartezeit selbst schreiben |
| Lauf hängt | nächster Lauf startet trotzdem; Zeitgrenze pro Lauf einstellbar | es kommt nichts mehr, bis jemand es bemerkt |
| Fehler sichtbar | Kubernetes zählt erfolgreiche und fehlgeschlagene Läufe | nur im Log |
| Metriken (F-12) | schwierig: beendeter Pod kann nicht abgefragt werden | einfach: Pod läuft immer |

## Entscheidung
**CronJob.**

## Begründung
**In meinen Worten:** CronJob, weil man so dem Hängenbleiben des Programms in einer Schleife aus dem Weg geht.

Dazu (von der KI vorgeschlagen):
- Der Sammler ist eine Aufgabe, die läuft und endet; der Code bleibt minimal (QZ-1).
- Ein hängender Lauf blockiert nicht alle folgenden (QZ-3).
- So steht es im Lernplan (Modul 7) und im Backlog (Scheibe 1g).

## Folgen
- **Metriken:** Prometheus holt Metriken ab, ein beendeter Pod liefert nichts mehr. ADR 6 muss das lösen (Sammler schickt Metriken aktiv, oder "letzter Erfolg" wird aus der Datenbank gelesen).
- Zeitgrenze pro Lauf und Verhalten bei überlappenden Läufen werden in Scheibe 1g festgelegt (Modul 7).
  **Festgelegt in 1g (17.12.2026):** `activeDeadlineSeconds: 300` (hängender Lauf endet nach 5 min), `concurrencyPolicy: Forbid` (nie zwei Läufe gleichzeitig; erst zusammen mit der Zeitgrenze sicher), `backoffLimit: 0` (Kubernetes wiederholt keinen fehlgeschlagenen Lauf, R-03), `startingDeadlineSeconds: 300` (verpasste Starts, z. B. im Standby, werden übersprungen; das 60-min-Fenster holt Ausfälle unter einer Stunde nach), je 3 Jobs in der History.
- Ein übersprungener Start erzeugt keinen Fehler und kein Event. Bemerkbar ist er nur an der Zeit seit dem letzten Lauf (Alarm A-03, Scheibe 6b).
- Beendete Pods bleiben als `Completed` stehen; ihre Logs sind lesbar.

## Quellen
- K8S-CRON: https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/
