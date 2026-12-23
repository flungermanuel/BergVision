# Entscheidungslog

## Was steht hier und wozu?
Jede Projektentscheidung mit Datum und Begründung. Neue Einträge kommen **unten dazu**; alte werden nie gelöscht oder umgeschrieben. Wird eine Entscheidung geändert, steht ein neuer Eintrag da, der auf den alten verweist ("ersetzt E-…").

Im Project Brief (Abschnitt 10) stehen nur die Entscheidungen, die **gerade gelten und die Arbeit steuern**. Die vollständige Geschichte steht hier.

In Firmen heißt so etwas Decision Log oder ADR (Architecture Decision Record).

| ID | Datum | Entscheidung | Begründung | Quelle |
|---|---|---|---|---|
| E-01 | 03.12.2026 | Review und professionelles Arbeiten mit KI sind das Hauptziel | Das will ich vor allem lernen; bei Zeitknappheit wird eher Funktionsumfang gekürzt als Review | Schritt 0 |
| E-02 | 03.12.2026 | Schlanker Umfang: eine Datenquelle, Metriken statt voller Telemetrie, kein Controller, drei Etappen | Das Projekt soll fertig werden und bei 15,4 GB RAM laufen | Schritt 0 |
| E-03 | 03.12.2026 | Trefferquote ohne vorab festen Zielwert | Ohne erste Messung wäre ein Zielwert geraten | Schritt 0 |
| E-04 | 03.12.2026 | Repository erst privat, später öffentlich | Veröffentlichen, wenn etwas Vorzeigbares da ist | Schritt 0 |
| E-05 | 03.12.2026 | Code englisch, Commits und Lerndoku deutsch | Code für Bewerbungen lesbar, Lernen in der Muttersprache | Schritt 0 |
| E-06 | 03.12.2026 | Budget in Stunden statt Wochen, je Etappe einmal + 10 h, dann streichen | Meine Zeit schwankt; feste Grenze verhindert ein Endlosprojekt | Schritt 1 |
| E-07 | 03.12.2026 | Go Stufe 1, Go Etappe 2, bedingtes Go Etappe 3 (Ollama-Test und Budget am Ende von Etappe 1) | Stufe 1 und Etappe 2 tragen allein; der Agent ist das größte Risiko | Schritt 1 |
| E-08 | 03.12.2026 | MVP: eine Station (Obergurgl), Temperatur, bis Grafana; Alarme nur in der Oberfläche; 90 Tage Aufbewahrung | Kleinste vorführbare Scheibe; Benachrichtigungen kosten Zeit ohne Lernwert | Schritt 2 |
| E-09 | 03.12.2026 | Stationen: Obergurgl, Umhausen, Neustift/Milders, Seefeld | Nahe am Wunschgebiet (Kühtai, Axamer Lizum haben keine Station), Temperatur und Schnee fast vollständig (30-Tage-Prüfung) | Schritt 2 |
| E-10 | 05.12.2026 | Etappe 3 bis Juni nicht eingeplant (Entscheidung bei M2), Schritte 4–6 in einer Woche (≤ 4 h), Q-09 nur beobachten | Nach Abzug von Silvester und Prüfungen nur 129 h verfügbar; so bleiben 21 % Puffer | Schritt 3 |
| E-11 | 05.12.2026 | MVP geteilt in Wochen-Scheiben 1a–1h | Keine Scheibe länger als eine Woche, jede einzeln vorführbar | Schritt 3 |
| E-12 | 05.12.2026 | Vorhersage-Frage im Diff-Review entfällt bei Planungs- und Doku-Schritten ohne Code oder YAML | Wirkte dort unnatürlich; bei Code und YAML bleibt sie, weil ich dort das Prüfen lerne | Schritt 3 |
| E-13 | 05.12.2026 | Entscheidungen in dieses Log auslagern; im Brief nur die geltenden | Der Brief muss als Gedächtnis zwischen den Sessions unter 1.500 Wörtern bleiben, sonst wird bei jedem Schritt Wichtiges weggekürzt | Schritt 3 |
| E-14 | 05.12.2026 | Commits ohne "Co-Authored-By"-Zeile | Meine Entscheidung | Schritt 3 |
| E-15 | 05.12.2026 | Lokaler Cluster mit kind (ADR 0001) | Offizielles Kubernetes-Projekt mit Standard-Kubernetes; k3d bleibt Ausweg bei Windows-Problemen (T4) | Schritt 4 |
| E-16 | 05.12.2026 | Datenbank PostgreSQL 18 (ADR 0002) | Ich hatte schon Berührungspunkte; einfaches SQL, `NULL` für fehlende Werte, in Grafana eingebaut | Schritt 4 |
| E-17 | 05.12.2026 | Sammler als CronJob (ADR 0003) | Ein hängender Lauf blockiert nicht alle folgenden, anders als eine Schleife | Schritt 4 |
| E-18 | 05.12.2026 | API mit FastAPI (ADR 0004) | Modernes Framework, weniger eigener Code | Schritt 4 |
| E-19 | 05.12.2026 | Nur YAML-Dateien, kein Helm oder Kustomize (ADR 0005) | Im Diff steht genau, was im Cluster landet; nur eine Umgebung | Schritt 4 |
| E-20 | 06.12.2026 | OTel-Metriken direkt an Prometheus, ohne Collector; Logs per `kubectl logs`; keine Traces (ADR 0006) | Ein Dienst weniger; die Vorteile des Collectors lohnen sich erst bei vielen Diensten | Schritt 4 |
| E-21 | 06.12.2026 | Agent als Skript auf dem Laptop, eigene Nur-Lese-Rolle, Modell erst nach dem Ollama-Test (ADR 0007) | Least Privilege: Der Cluster verhindert Änderungen, nicht der Agent | Schritt 4 |
| E-22 | 06.12.2026 | Grafana-Dashboards und -Datenquellen als Dateien im Git (Provisioning), kein Volume für Grafana | Dashboard überlebt Neustarts und ist im Diff prüfbar | Schritt 4 |
| E-23 | 08.12.2026 | Sammler nutzt den Endpunkt `historical` mit 60-Minuten-Fenster statt `current`; Q-02 erlaubt jetzt Nachholen | Ein ausgefallener Lauf hinterlässt sonst eine dauerhafte Lücke; Duplikate verhindert der Primärschlüssel | Schritt 5 |
| E-24 | 08.12.2026 | Schwellen "unplausibler Sprung" bestätigt: Temperatur > 5 °C in 10 min, Schneehöhe > 30 cm in 1 h | Erster Wert; normal sind Zehntelgrade pro 10 min (Stichprobe 08.12.), wird in 8b gemessen | Schritt 5 |
| E-25 | 08.12.2026 | Datenmodell: 4 Tabellen (`station`, `measurement`, `fetch_log`, `quality_flag`), Rohwert und Urteil getrennt, Werte als `numeric` | Rohwerte bleiben unverändert in einer Tabelle; `numeric` macht exakte Stichproben möglich | Schritt 5 |
| E-26 | 08.12.2026 | Zusammenlegen der Scheiben 6b und 6c erst in Schritt 6 entscheiden | Betrifft die Planung, nicht das Design | Schritt 5 |
| E-27 | 11.12.2026 | Gerüst: uv mit Python 3.12, pytest und ruff; minimale CI mit GitHub Actions; Code unter MIT; Cluster mit Kubernetes v1.37.0 aus `cluster/kind-config.yaml` | Lokal, CI und Image nutzen dieselben Versionen; die CI ist ein zweiter, unabhängiger Beweis und ersetzt kein Review | Schritt 6 |
| E-28 | 11.12.2026 | Scheiben 6b und 6c zu 6b zusammengelegt, geschätzt 8 h statt 10 h (löst E-26) | Laut ADR 0006 schickt der Sammler von Anfang an per OpenTelemetry; einen direkten Vorläufer gibt es nicht | Schritt 6 |
| E-29 | 12.12.2026 | Grafana in 1c: kein Service (Port-Forward aufs Deployment), noch keine Ressourcen-Grenzen und Gesundheitsprüfungen | Services kommen in 1d, Prüfungen in Modul 8; bis dahin meldet der Pod `1/1`, bevor Grafana antwortet | Schritt 7, 1c |
| E-30 | 12.12.2026 | Startseite als ConfigMap über den Standard-Startseiten-Pfad, Ansehen ohne Login (Rolle `Viewer`), Admin-Passwort als von Hand angelegtes Secret | Hinweise sind ohne Login sichtbar; kein Standard-Passwort (B-03) und nichts Geheimes im Git | Schritt 7, 1c |
| E-31 | 14.12.2026 | S-3 geändert: Ein `NULL` darf von einem späteren Lauf gefüllt werden, ein vorhandener Wert wird nie überschrieben | GeoSphere liefert Werte nach (12.12. 18:10 UTC); sonst blieben Lücken, obwohl die Quelle den Wert hat | Schritt 7, 1d |
| E-32 | 14.12.2026 | Secrets werden von Hand angelegt; im Git liegt nur eine Vorlage mit `bitte-ersetzen` in `k8s/beispiele/` | `kubectl apply -f k8s/` nimmt Unterordner nicht mit, echte Passwörter werden so nicht versehentlich überschrieben (R-06) | Schritt 7, 1e |
| E-33 | 14.12.2026 | Station als zwei Umgebungsvariablen aus der ConfigMap `collector-config`; der Sammler prüft sie vor der Anfrage und legt eine Station nur an, wenn Werte kommen | Stationswechsel ohne neues Image; ein Tippfehler erzeugt keine falsche Station | Schritt 7, 1e |
| E-34 | 22.12.2026 | Grafana liest mit eigener Datenbank-Rolle `grafana_leser` (nur `SELECT` auf `station` und `measurement`), Passwort als von Hand angelegtes Secret `grafana-datenbank` | Das Dashboard ist ohne Login offen, und jeder Besucher kann über Grafana eigenes SQL schicken; mit dem Administrator könnte er Daten löschen (geprüft: `DELETE` wird verweigert) | Schritt 7, 1h |
| E-35 | 22.12.2026 | Grafana lädt beim Start keine Plugins nach (`GF_PLUGINS_PREINSTALL_DISABLED`) | Sonst kommen bei jedem neuen Pod die neuesten Versionen aus dem Internet, das feste Image sagt nicht mehr, was läuft (B-10); die eingebauten Plugins reichen | Schritt 7, 1h |
| E-36 | 22.12.2026 | Die Kurve reißt ab, wenn mehr als 15 min zwischen zwei Werten liegen | Bei einem Ausfall fehlen die Zeilen ganz, `NULL` allein reicht nicht; eine Linie würde Messungen vortäuschen | Schritt 7, 1h |
| E-37 | 24.12.2026 | Repository bleibt öffentlich (löst "erst privat" aus E-04 ab); Demo-Video als GitHub-Release `demo-video-v1` statt im Git | Mit MVP und Demo-Video ist etwas Vorzeigbares da (Bedingung aus E-04); 14 MB Video würden dauerhaft in der Git-Historie bleiben | Demo-Video |
