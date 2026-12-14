# Lernstand

## Rahmenbedingungen (02.12.2026)
- Betriebssystem: Windows 11 Home
- Zeit pro Woche: 5 Stunden

## Fortschritt
| Modul | Status | Unsicher bei | Wichtigste Entscheidung (1-2 Sätze) |
|---|---|---|---|
| 0 Container und Docker | erledigt (02.12.2026) | `-v`-Syntax (Quelle:Ziel), Image-Tag exakt tippen (`0.1` nicht `01`), Vorhersage vor dem Ausführen schreiben | Sammler wird als Image mit fester Version (`python:3.12-slim`, nie `latest`) gebaut. Daten gehören nie in den Container, sondern in ein Volume, weil Container beim Löschen alles verlieren. |
| 1 Was ist Kubernetes | erledigt (12.12.2026) | Node ist ein Rechner, keine Messstation; `Ready` heißt nicht, dass alle Pods bereit sind (`kubectl get pods -A`, Spalte `READY`); `RESTARTS` zählt Neustarts, nicht Pods; Control Plane ist die ganze Steuerebene, den Node wählt der Scheduler | Lokaler kind-Cluster mit genau einem Node. Das spart RAM und reicht, um die Konzepte zu lernen. |
| 2 Pod | erledigt (12.12.2026) | Ein Image ersetzt keine Pods, das macht ein Controller (Deployment, Modul 3); der Node hat ein eigenes Image-Lager (`kind load`); im Cluster startet kubelet mit containerd die Container, nicht Docker; `Always` führt auch bei Erfolg zu `CrashLoopBackOff` | Der Sammler läuft in 1b als einzelner Pod mit `restartPolicy: Never`, ohne Sonderrechte und ohne API-Ausweis. Er soll einmal laufen und enden. |
| 3 Deployment und ReplicaSet | erledigt (12.12.2026) | Warum ein laufender Pod ohne ConfigMap weiterläuft, ein neuer aber nicht (zweimal erklärt); die ConfigMap liegt nicht im ReplicaSet; `apply` setzt Änderungen von Hand zurück (`replicas`); `1/1` heißt nicht, dass das Programm antwortet | Grafana läuft als Deployment, weil es dauerhaft laufen soll: Fehlt der Pod, legt das ReplicaSet einen neuen an. Die Startseite liegt in einer ConfigMap, damit sie den Pod überlebt und im Git prüfbar ist. |
| 4 Service und Netzwerk | erledigt (14.12.2026) | Das Volume ist der Speicher, nicht der Datenbank-Pod; der Service prüft nur das Label (nicht Inhalt oder Passwort); die Datenbank verbindet sich nicht zum Service, er sucht die Pods; `429` kommt von GeoSphere, `database:` von unserer Datenbank; die 60 Minuten sind unsere Abfrage, GeoSphere speichert mehr | Der Sammler erreicht die Datenbank nur über den Service-Namen `postgres`: Er bleibt gleich, auch wenn der Pod ersetzt wird. Ein leerer Wert darf später gefüllt werden, ein vorhandener nie (E-31). |


## Arbeitsweise (ab 03.12.2026)
- **Hauptziel:** KI-geschriebenen Code reviewen und professionell mit KI arbeiten.
- **Umfang:** schlank, drei Etappen (`docs/project-brief.md`, Abschnitt 4). Gekürzt wird beim Bauen, nicht beim Review.
- **Pro Änderung:** Vorhersage → Diff lesen → Beweis prüfen → Entscheidung mit Grund → erst dann Commit (`REVIEW-TRAINING.md`).

## Projekt-Schritte
| Schritt | Status | Notiz |
|---|---|---|
| 2 Anforderungen und Scope | erledigt (03.12.2026) | MVP: Obergurgl, nur Temperatur, bis Grafana. Stationen für Scheiben 2 und 3: Obergurgl, Umhausen, Neustift/Milders, Seefeld. Nebenbei vorab verstanden (Module noch nicht abgeschlossen): Cluster, Soll gegen Ist, Pod wird neu gestartet, Daten überleben nur im Volume. |
| 6 Setup | erledigt (11.12.2026) | Gerüst steht (uv, pytest, ruff, Dockerfile ohne root, kind-Datei, CI, Secret-Scan). Befehle in `CLAUDE.md`, Beweise in `docs/ergebnisse/06-setup-checkliste.md`. Vorab verstanden (Module noch nicht abgeschlossen): virtuelle Umgebung, Node = Docker-Container, Image liegt nicht automatisch im Cluster, CI läuft erst nach dem Push. |
| 7 Implementierung | offen | Scheibe 1a fertig (12.12.2026): Cluster mit einem Node. Geübt: Node-Container stoppen und starten, `coredns`-Pod löschen (Ersatz mit neuem Namen). Scheibe 1b (12.12.2026): Sammler holt als Pod echte Werte; Bruch-Übung mit falschem Image-Namen (`ImagePullBackOff`). Scheibe 1c (12.12.2026): Grafana mit Pflichthinweisen läuft; Bruch-Übung mit gelöschter ConfigMap (`FailedMount`), dazu skaliert und zurückgerollt. Scheibe 1d (14.12.2026): Sammler speichert über den Service in PostgreSQL; Bruch-Übung mit gelöschtem Datenbank-Pod (0 Werte, danach nur die 7 der letzten Stunde) und mit fremdem Pod mit gleichem Label (2 Adressen). |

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
| 10.12.2026, `452f4d7` | Python-Gerüst mit uv, pytest, ruff; Sammler nach `src/` überführt (Schritt 6.1) | "Python 3.12, die Pakete landen in der virtuellen Umgebung von uv." Richtig; übersehen: uv lädt Python selbst herunter und legt `uv.lock` an | 8 Dateien, +198 / -8 | Neue Abhängigkeit hatchling unbestellt; ruff hätte auch Markdown formatiert (auf meinen Wunsch beschränkt) | 2 Tests bestanden, ruff ohne Befund (von KI ausgeführt) | Übernommen, mit Änderung: Docs sollen nicht verändert werden |
| 10.12.2026, `e4f0e7d` | Dockerfile ohne root, `.dockerignore`, LF-Zeilenenden (6.2) | "Eine Zeile mit Zeit, dann Ende; Schreiben nach `/etc` wird verweigert." Richtig | 4 Dateien, +26 / -11 | Fremdes `w` in einem Schritt-Prompt gefunden und entfernt; ohne pip im Image reicht das ab Scheibe 1d nicht mehr | `uid=10001`, "Permission denied" bei `/etc` und eigenem Code (von KI ausgeführt) | Übernommen (keine Begründung genannt) |
| 10.12.2026, `e305cde` | kind-Cluster als Datei mit fester Version (6.3) | "6 Zeilen und online; Container in Docker sichtbar; Image wird mit dem Cluster gelöscht." Nur die zweite richtig: 1 Zeile pro Node, erst `NotReady` dann `Ready`; das Image bleibt, es liegt nicht im Cluster | 1 Datei, +9 | Docker darf nur 7,44 GiB; fremde Container liefen mit | Zweimal erstellt und gelöscht, Image danach noch da (von KI ausgeführt) | Übernommen (keine Begründung genannt) |
| 11.12.2026, `da8c62e` | Secret-Scan, CI, MIT-Lizenz, README (6.4) | gitleaks: "findet es in der Historie, im Ordner nichts, weil gelöscht" (falsch: Historie kennt nur Commits). CI: "fehlschlagender Test blockiert den Push" (falsch: CI läuft danach); "Passwort in altem Commit macht CI rot" (richtig) | 4 Dateien, +85 | `.gitignore` ließ `probe.env` durch (Fehler der KI aus 6.1); ich habe "1 commit" gemeldet, im Log standen 21 | Testschlüssel gefunden; CI grün, "21 commits scanned" (Log von mir angesehen) | Übernommen (keine Begründung genannt) |
| 11.12.2026, `526d5ba` | Abschluss Schritt 6: Befehle, Checkliste, Brief, E-27, E-28 | entfällt (Doku) | 6 Dateien | KI hat Speicher-Risiko im Brief ergänzt und Backlog-Status nachgeführt; `kind load` nicht erprobt | Brief 1.498 Wörter (von KI ausgeführt) | Übernommen (keine Begründung genannt) |
| 12.12.2026, `bcbafe3` | GeoSphere-Antwort in Logzeilen umwandeln, `null` als fehlend (1b, Teil 1) | Für die ganze Scheibe: "echte Abfrage für Obergurgl, Werte im Log, noch nicht dauerhaft speichern". Richtig | 3 Dateien, +64 / -1 | Zwei Tests mehr als im Plan; Werte werden noch nicht auf "ist eine Zahl" geprüft (für 1d vorgeschlagen) | 6 Tests, ruff ohne Befund; Test schlug vorher fehl (von KI ausgeführt) | Übernommen (keine Begründung genannt) |
| 12.12.2026, `d7a556d` | Echter Abruf mit 30 s Zeitlimit, kein zweiter Versuch (1b, Teil 2) | keine eigene notiert | 2 Dateien, +115 / -18 | Platzhalter-Tests ersetzt (angekündigt); 429 nur simuliert; Weiterleitungen würden auch zu anderen Servern gehen | 9 Tests, ruff ohne Befund, ein echter Lauf mit 7 Werten (von KI ausgeführt) | Übernommen (keine Begründung genannt) |
| 12.12.2026, `6f70255` | Sammler als einzelner Pod ohne Sonderrechte (1b, Teil 3) | Pod nach Lauf: "nicht ready, weil der Sammler abgeschlossen hat". Halb richtig: ohne `restartPolicy: Never` würde er immer neu starten | 1 Datei, +27 | KI hat Labels ergänzt und die Ausweis-Zeile vorgeschlagen | Probelauf, Pod `Completed`, `RESTARTS 0`, Temperaturen im Log, kein Ausweis eingehängt (von KI ausgeführt) | Geändert: mit Ausweis-Zeile (keine Begründung genannt) |
| 12.12.2026, `63f46d7` | Grafana als Deployment ohne root, Passwort aus Secret (1c, Teil 1) | Dashboard von Hand ist nach Pod-Löschen weg, Startseite bleibt (richtig). Neue Objekte: "ConfigMap, Deployment" (unvollständig: ReplicaSet, Pod und Secret fehlten) | 2 Dateien, +41 / -1 | Ohne Gesundheitsprüfung meldet der Pod zu früh `1/1`; erster Port-Forward brach ab, Ursache nicht geklärt; Gruppe `root` aus dem Image übernommen | Pod `Running`, `uid=472`, Login-Seite HTTP 200 (von KI ausgeführt) | Übernommen (keine Begründung genannt) |
| 12.12.2026, `1b91313` | Startseite mit Pflichthinweisen aus einer ConfigMap, Ansehen ohne Login (1c, Teil 2) | "Ein anderer Pod". Richtig | 4 Dateien, +59 / -1 | Test prüft nur die Datei, nicht die Anzeige; ohne Login erreichen auch andere Pods im Cluster die Seite | Test schlug vorher fehl, dann 11 bestanden; beide Hinweise im Browser ohne Login, Benutzerliste HTTP 403 (von KI ausgeführt) | Übernommen (keine Begründung genannt) |

*Einträge zu `2356360`, `1eac781`, `5e4abd6`, `1e9620e` und `33cd7e6` auf meine Bitte von der KI formuliert.*
*Die fünf Einträge aus Schritt 6 (`452f4d7` bis `526d5ba`) ebenfalls. Die Commits aus den Schritten 3 bis 5 haben noch keinen Eintrag.*
*Die drei Einträge aus Scheibe 1b ebenfalls auf meine Bitte von der KI formuliert.*
*Die zwei Einträge aus Scheibe 1c ebenfalls auf meine Bitte von der KI formuliert.*

## Mustertabelle (Auswertung nach je 10 Reviews)
| Fehlertyp | Wie oft | Wie gefunden | Neue Regel |
|---|---|---|---|
| KI behauptet etwas, ohne es ausreichend zu prüfen (Stichprobe von einem Zeitpunkt; `.gitignore`-Schutz nicht ausprobiert) | 2 | 30-Tage-Abfrage; Gegenprobe mit Testschlüssel | Vorschlag: Jeder behauptete Schutz bekommt eine Gegenprobe |
| KI ergänzt Inhalte, um die ich nicht gebeten habe | mehrfach (u. a. `2356360`, `1eac781`, `5e4abd6`) | Meldung "Unerbetenes" im Review | keine, Regel 4 greift schon |

*Erste Auswertung nach 10 Einträgen, Entwurf der KI (11.12.2026). Die vorgeschlagene Regel gilt erst, wenn ich sie bestätige.*
