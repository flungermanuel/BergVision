# Schritt 2: Anforderungen (03.12.2026)

## Was steht hier und wozu?
Jede Zeile ist **eine** prüfbare Aussage darüber, was BergVision können muss. Jede hat eine ID (zum Beispiel `F-01`), damit ich bei jedem Diff fragen kann: Zu welcher Anforderung gehört das, und ist das Akzeptanzkriterium erfüllt?

- **Art F (funktional):** *Was* das System tut.
- **Art Q (Qualität):** *Wie gut* es das tut, mit einer Zahl.
- **Art R (Randbedingung):** von außen vorgegeben, nicht verhandelbar.
- **Priorität:** Muss / Soll / Kann. Gekürzt wird von unten (Kann zuerst).
- **Stufe:** 1 = Berg-Datenplattform, 2 = Mini-Dynatrace. Dahinter die Etappe (E1 bis E3).
- **MVP:** ja = gehört zur kleinsten vorführbaren Version (siehe `02-scope.md`).

Stufe 1 ist ausführlich, Stufe 2 grob. Stufe 2 wird nach Etappe 1 verfeinert.

## Stationen (Stand der Prüfung 03.12.2026)
Wunschgebiet: Kühtai, Hochgurgl/Obergurgl, Axamer Lizum. Ergebnis aus der GeoSphere-Stationsliste (TAWES, 288 Stationen, per API abgefragt):

| Wunschort | TAWES-Station dort? | Nächste Stationen (Luftlinie) |
|---|---|---|
| Hochgurgl/Obergurgl | **ja:** OBERGURGL (11127), 1941 m, 2 km | PITZTALER GLETSCHER (11316), 2864 m, 15 km |
| Kühtai | **nein** | UMHAUSEN (11117), 1035 m, 11 km; HAIMING (11309), 659 m, 11 km |
| Axamer Lizum | **nein** | NEUSTIFT/MILDERS (11324), 1007 m, 10 km; PATSCHERKOFEL (11126), 2251 m, 12 km |

**Datenprüfung über 30 Tage** (03.11. bis 03.12.2026, alle 51 aktiven Tiroler Stationen, eine Anfrage). Prozent = Anteil der 10-Minuten-Zeitpunkte mit Wert:

| Station | Höhe | Schneehöhe | Temperatur | Entfernung zu Kühtai |
|---|---|---|---|---|
| OBERGURGL (11127) | 1941 m | 81 % | 100 % | 37 km |
| UMHAUSEN (11117) | 1035 m | 100 % | 100 % | 11 km |
| NEUSTIFT/MILDERS (11324) | 1007 m | 100 % | 100 % | 21 km |
| SEEFELD (11119) | 1182 m | 100 % | 100 % | 17 km |
| PITZTALER GLETSCHER (11316) | 2864 m | 100 % | 0 % | 33 km |

Tirol gesamt: 28 Stationen mit mindestens 99 % Schneehöhe, 21 ganz ohne. "Vorhanden" heißt nicht "richtig": KOESSEN (588 m) meldete einmal 158 cm bei sonst 0 bis 1 cm, vermutlich ein Messfehler (Fall für F-10). 30 Tage Frühwinter sagen nichts über einen ganzen Winter.

*Korrektur:* Eine frühere Stichprobe mit nur einem Zeitpunkt hatte für OBERGURGL keine Schneehöhe gezeigt. Die 30-Tage-Prüfung widerlegt das. Ein Zeitpunkt reicht nicht für eine Aussage über eine Datenquelle.

**Entscheidung (03.12.2026):**
- MVP (Scheibe 1): OBERGURGL, nur Temperatur.
- Scheiben 2 und 3: OBERGURGL, UMHAUSEN, NEUSTIFT/MILDERS, SEEFELD. Alle vier mit vollständiger Temperatur und (fast) vollständiger Schneehöhe, nahe am Wunschgebiet.
- PITZTALER GLETSCHER nicht, weil die Temperatur ganz fehlt.

## Funktionale Anforderungen

| ID | Anforderung | Art | Stufe | Priorität | Akzeptanzkriterium | MVP |
|---|---|---|---|---|---|---|
| F-01 | Der Sammler holt alle 10 Minuten die Lufttemperatur (`TL`) der MVP-Station von GeoSphere TAWES. | F | 1 / E1 | Muss | Nach 60 Minuten Laufzeit zeigt das Log 6 Abrufe, und in der Datenbank stehen mindestens 5 neue Werte. | ja |
| F-02 | Der Sammler speichert jeden Wert unverändert, mit Station, Parameter, Messzeit und Abrufzeit. | F | 1 / E1 | Muss | 3 zufällig gewählte Werte in der Datenbank stimmen mit der API-Antwort überein. | ja |
| F-03 | Fehlt ein Wert in der Antwort (`null`), wird er als fehlend gespeichert, nie als 0 oder Schätzwert. | F | 1 / E1 | Muss | Test mit einer Antwort, die `null` enthält: in der Datenbank steht "fehlend", nicht 0. | ja |
| F-04 | Das Dashboard zeigt den Temperaturverlauf der letzten 24 Stunden je Station. | F | 1 / E1 | Muss | Screenshot zeigt Verlauf über 24 h; Werte stimmen stichprobenartig (3 Werte) mit der Datenbank überein. | ja |
| F-05 | Der Sammler holt für 3 bis 5 Stationen Temperatur und Windgeschwindigkeit (`FF`), alle Stationen in einer Anfrage. | F | 1 / E1 | Muss | Datenbank enthält nach 60 Minuten Werte für jede konfigurierte Station und beide Parameter; Log zeigt 1 Anfrage pro Lauf. | nein |
| F-06 | Die Stationsliste lässt sich ändern, ohne ein neues Image zu bauen. | F | 1 / E1 | Soll | Eine Station hinzufügen: nur die Konfiguration ändert sich (Diff), kein neues Image; Werte der neuen Station erscheinen nach dem nächsten Lauf. | nein |
| F-07 | Der Sammler holt die Schneehöhe (`SCHNEE`), sofern der Schneedaten-Test bestanden ist (mindestens 3 Stationen mit Schneehöhe). | F | 1 / E1 | Kann | Dashboard zeigt Schneehöhe für jede Station, die sie liefert; Stationen ohne Schneehöhe zeigen "keine Daten", nicht 0. | nein |
| F-08 | Eine API liefert über einen Endpunkt die letzten Werte einer Station als JSON. | F | 1 / E1 | Soll | Aufruf mit Stations-ID liefert JSON mit den Werten der letzten Stunde; unbekannte ID liefert Fehler 404. | nein |
| F-09 | Regel "Station fehlt": Kommt von einer Station 30 Minuten lang kein Wert an, wird ein Alarm ausgelöst. | F | 1 / E2 | Muss | Siehe Q-05. | nein |
| F-10 | Regel "unplausibler Sprung": Ein Wert, der sich zu schnell ändert, wird als Ausreißer markiert und löst einen Alarm aus. Schwellen (bestätigt 08.12.2026, E-24): Temperatur mehr als 5 °C in 10 Minuten; Schneehöhe mehr als 30 cm in 1 Stunde (nur mit F-07). | F | 1 / E2 | Muss | Eingebauter Testsprung (Temperatur +8 °C in 10 Minuten) wird markiert und alarmiert; ein Sprung von +3 °C nicht. | nein |
| F-11 | Alarme sind nur in der Oberfläche sichtbar (Grafana oder Prometheus), keine Mail und keine Messenger-Nachricht. | F | 1 / E2 | Muss | Ausgelöster Alarm erscheint in der Alarm-Übersicht; es gibt keine Benachrichtigungs-Konfiguration nach außen. | nein |
| F-12 | Die Plattform meldet eigene Metriken an Prometheus, mindestens: Sammler-Lauf erfolgreich/fehlgeschlagen und Zeitpunkt des letzten erfolgreichen Laufs. | F | 1 / E2 | Muss | Prometheus-Abfrage zeigt beide Metriken; nach einem absichtlich fehlgeschlagenen Lauf steigt der Fehlerzähler. | nein |
| F-20 | Die Plattform liefert OpenTelemetry-Metriken an Prometheus. | F | 2 / E2 | Muss | grob, wird verfeinert | nein |
| F-21 | 5 Chaos-Szenarien mit schriftlich festgelegter Ursache, je als Skript auslösbar und rückgängig zu machen. Festgelegt, **bevor** der Agent gebaut wird. | F | 2 / E2 | Muss | grob: Szenarien-Liste mit Datum im Git, älter als der erste Agent-Commit | nein |
| F-22 | Ein Agent (Python, Ollama) nutzt 3 Werkzeuge (Metriken abfragen, Logs lesen, Pod-Status prüfen) und nennt eine Ursachenvermutung mit Begründung. | F | 2 / E3 | Muss | grob, wird verfeinert | nein |
| F-23 | Ein Prüfstand führt die Szenarien aus und wertet die Agent-Antworten aus. | F | 2 / E3 | Muss | grob: siehe Q-07 | nein |

## Qualitätsanforderungen

| ID | Anforderung | Art | Stufe | Priorität | Akzeptanzkriterium | MVP |
|---|---|---|---|---|---|---|
| Q-01 | Datenalter: Der neueste Wert im Dashboard ist höchstens 30 Minuten alt, solange die Quelle liefert. | Q | 1 / E1 | Muss | 3 Stichproben an verschiedenen Tagen: Zeitstempel des neuesten Werts im Dashboard minus aktuelle Zeit ≤ 30 min. Ungeprüft: Verzögerung, mit der GeoSphere selbst die Werte bereitstellt. | ja |
| Q-02 | Ausfall der Quelle: Ist GeoSphere nicht erreichbar, bleiben gespeicherte Daten erhalten, es werden keine Werte erfunden, und nach Rückkehr der Quelle kommen innerhalb von 20 Minuten wieder neue Werte. Was die Quelle nachliefert, darf nachgeholt werden (geändert 08.12.2026, E-23). | Q | 1 / E1 | Muss | Quelle 30 Minuten unerreichbar machen (falsche Adresse): Anzahl Werte vorher bleibt gleich, Abrufprotokoll zeigt die fehlgeschlagenen Läufe, nach Korrektur neuer Wert ≤ 20 min; nachgeholte Werte stimmen mit der API überein. | ja |
| Q-03 | Persistenz: Die Daten überstehen einen Neustart des Datenbank-Pods. | Q | 1 / E1 | Muss | Anzahl Werte zählen, Datenbank-Pod löschen, nach Neustart erneut zählen: gleiche Anzahl. | ja |
| Q-04 | Aufbewahrung: Werte werden 90 Tage gespeichert, ältere gelöscht. | Q | 1 / E1 | Soll | Konfiguration zeigt 90 Tage; ein künstlich eingefügter, 91 Tage alter Wert ist nach der Aufräumung weg. | nein |
| Q-05 | Zeit bis Alarm "Station fehlt": Der Alarm ist frühestens 30 und spätestens 40 Minuten nach dem letzten Wert sichtbar. | Q | 1 / E2 | Muss | Sammler für eine Station stoppen, Zeit bis zum Alarm messen: zwischen 30 und 40 min. | nein |
| Q-06 | Anomalieerkennung messen: Erkennungsrate und Fehlalarme werden mit einem Testdatensatz gemessen und berichtet. Zielwert erst nach der ersten Messung. | Q | 1 / E2 | Muss | Testdatensatz mit mindestens 10 eingebauten Sprüngen und 10 Lücken; Bericht nennt "erkannt X von Y" und "Fehlalarme pro Woche echter Daten". | nein |
| Q-07 | Trefferquote des Agenten messen: 5 Szenarien × mindestens 5 Läufe. Was als Treffer zählt, steht vor der Messung schriftlich fest. Zielwert erst nach der ersten Messung. | Q | 2 / E3 | Muss | Bericht nennt Trefferquote, Anzahl erfundener Zahlen und Grenzen der Messung. | nein |
| Q-08 | Antwortzeit des Agenten: höchstens 2 Minuten pro Untersuchung. | Q | 2 / E3 | Muss | Prüfstand misst Zeit je Lauf; Maximum ≤ 2 min. | nein |
| Q-09 | Speicher: Cluster, Datenbank und Monitoring zusammen brauchen höchstens 12 GB RAM. | Q | 1 / E2 | Soll | `docker stats` bei laufendem System; Summe ≤ 12 GB. | nein |

## Randbedingungen

| ID | Anforderung | Art | Stufe | Priorität | Akzeptanzkriterium | MVP |
|---|---|---|---|---|---|---|
| R-01 | Namensnennung (CC BY 4.0) ist im Dashboard sichtbar: "Datenquelle: GeoSphere Austria". Genauen Wortlaut vor dem Dashboard-Bau in GEO-TAWES nachlesen. | R | 1 / E1 | Muss | Screenshot des Dashboards zeigt die Namensnennung ohne Scrollen. | ja |
| R-02 | Hinweis im Dashboard: "Kein Warndienst. Keine Lawinenwarnung. Es gilt der amtliche Lawinenlagebericht." | R | 1 / E1 | Muss | Screenshot des Dashboards zeigt den Hinweis ohne Scrollen. | ja |
| R-03 | Anfragelimit GeoSphere (laut GEO-LIMIT, abgerufen 03.12.2026: 240 Anfragen pro Stunde, 5 pro Sekunde, 1 Million Werte pro Anfrage): Der Sammler bleibt bei höchstens 12 Anfragen pro Stunde und wiederholt bei Fehler 429 nicht sofort. | R | 1 / E1 | Muss | Log einer Stunde: Anzahl Anfragen ≤ 12; Test mit simulierter 429-Antwort: kein zweiter Versuch im selben Lauf. | ja |
| R-04 | Nur eine Datenquelle: GeoSphere TAWES. | R | 1 / E1 | Muss | Im Code gibt es nur Abrufe an `dataset.api.hub.geosphere.at`. | ja |
| R-05 | Betrieb lokal und kostenlos, Cluster mit einem Node (kind oder k3d). | R | 1 / E1 | Muss | `kubectl get nodes` zeigt genau einen Node; keine Cloud-Ressourcen. | ja |
| R-06 | Keine echten Zugangsdaten im Git, Secrets nur als gekennzeichnete Beispiele. | R | 1 / E1 | Muss | Im Diff-Review jedes Commits geprüft; Beispielwerte heißen erkennbar so (z. B. `example-password`). | ja |
| R-07 | Der Agent darf nur lesen. | R | 2 / E3 | Muss | Versuch, mit dem Zugang des Agenten einen Pod zu löschen, lehnt der Cluster ab ("forbidden"). | nein |
