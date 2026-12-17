# Schritt 7: Scheibenliste und Zwischenstand (11.12.2026)

## Was steht hier und wozu?
Diese Liste ist das Gedächtnis von Schritt 7. Nach jeder Phase trage ich hier ein, wo eine Scheibe steht. So kann eine neue Session an der richtigen Stelle weitermachen.

- **Quelle:** `03-backlog.md` (Reihenfolge, Aufwand, Risiko), `02-anforderungen.md` (Akzeptanzkriterien).
- **Phasen** (aus `docs/prompts/07-implementierung.md`): 0 Ankommen, 1 Verstehen, 2 Planen, 3-6 Schleife pro Teilschritt (Test, Umsetzen, Beweisen, Review), 7 Ausrollen, 8 Brechen, 9 Abschließen.
- **Phase-Spalte:** letzte abgeschlossene Phase. `–` heißt: noch nicht begonnen.
- **Status:** offen / angefangen / fertig. Schritt 7 ist erst "erledigt", wenn alle MVP-Scheiben "fertig" sind.
- **Reihenfolge:** riskante Scheiben zuerst (Risiko-ID aus `03-risiken.md`), soweit eine Scheibe nicht die vorherige braucht.

## Scheiben

| Scheibe | Anforderungs-IDs | Akzeptanzkriterien (Kurzform) | Module | MVP | Risiko | Phase | Status |
|---|---|---|---|---|---|---|---|
| 1a | R-05 | `kubectl get nodes` zeigt genau einen Node im Zustand `Ready`; keine Cloud-Ressourcen | 1 | ja | **hoch** (T4) | 9 | fertig (12.12.2026) |
| 1b | F-01 (Abruf), F-03, R-03, R-04 | Sammler-Image läuft einmal als Pod und schreibt die Temperatur von Obergurgl ins Log; Test mit `null`: "fehlend", nicht 0; Test mit simulierter 429: kein zweiter Versuch; Code ruft nur `dataset.api.hub.geosphere.at` auf | 2 (Modul 0 als Grundlage) | ja | **hoch** (T2) | 9 | fertig (12.12.2026) |
| 1c | R-01, R-02 | Grafana läuft als Deployment, per Port-Forward im Browser; Startseite zeigt ohne Scrollen den Hinweis "Kein Warndienst …" und "Datenquelle: GeoSphere Austria" (Wortlaut vorher in GEO-TAWES nachlesen) | 3, 10 (Grafana) | ja | mittel (T4) | 9 | fertig (12.12.2026) |
| 1d | F-02 | Datenbank läuft (noch ohne Volume) hinter einem Service; Sammler-Pod schreibt einen Wert über den Service-Namen; 3 zufällige Werte stimmen mit der API-Antwort überein | 4 | ja | **hoch** (T5) | 9 | fertig (14.12.2026) |
| 1e | R-06 | Namespace `plattform`; Station als ConfigMap, Datenbank-Passwort als Secret mit erkennbarem Beispielwert; Secret-Scan ohne Fund | 5 | ja | niedrig | 9 | fertig (14.12.2026) |
| 1f | Q-03 | Datenbank als StatefulSet mit Volume: Werte zählen, Pod löschen, nach Neustart gleiche Anzahl; RAM mit `docker stats` notiert | 6 | ja | mittel (T1) | 9 | fertig (15.12.2026) |
| 1g | F-01, F-02, Q-02, R-03 | Sammler als CronJob alle 10 min: nach 60 min 6 Abrufe im Log, mindestens 5 neue Werte; Quelle 30 min unerreichbar: Anzahl Werte bleibt, danach neuer Wert in höchstens 20 min; höchstens 12 Anfragen pro Stunde | 7 | ja | mittel (T2) | – | offen |
| 1h | F-04, Q-01, R-01, R-02 | Grafana liest aus der Datenbank: Temperaturverlauf der letzten 24 h; 3 Werte stimmen mit der Datenbank überein; neuester Wert höchstens 30 min alt (3 Stichproben an verschiedenen Tagen) → **MVP fertig** | 10 (Grafana) | ja | mittel (T5) | – | offen |
| 2 | F-05, F-06 | 4 Stationen, Temperatur und Wind in einer Anfrage (1 Anfrage pro Lauf); neue Station nur per Konfiguration, kein neues Image | 5, 7 (Wiederholung) | nein | niedrig | – | offen |
| 4 | F-08 | API: letzte Werte einer Station als JSON; unbekannte ID gibt 404 | 3, 4 (Wiederholung) | nein | mittel | – | offen |
| 5 | Q-04 | Aufbewahrung 90 Tage; künstlich eingefügter, 91 Tage alter Wert ist nach der Aufräumung weg | 6 (Wiederholung) | nein | niedrig | – | offen |
| 3 | F-07 | Schneehöhe für 4 Stationen; Stationen ohne Schneehöhe zeigen "keine Daten", nicht 0 | – | nein | niedrig (T2) | – | offen |
| OT | (Vorbereitung Q-08) | Ollama-Test: kleines Modell auf meinem Rechner, Antwortzeit und RAM notiert | – | nein | **hoch** (T3) | – | offen |
| 6a | (Grundlage F-12) | Ressourcen-Grenzen und Gesundheitsprüfungen für Sammler und Datenbank; Bruch: zu kleines Speicherlimit zeigt `OOMKilled` | 8 | nein | mittel | – | offen |
| 6b | F-12, F-20 | Prometheus läuft; Sammler meldet Erfolg/Fehler und Zeit des letzten Erfolgs; Fehlerzähler steigt nach absichtlichem Fehler | 10 (Prometheus), 14 | nein | mittel (T1) | – | offen |
| 7 | F-09, F-11, Q-05 | Alarm "Station fehlt" in der Oberfläche, 30 bis 40 min nach dem letzten Wert | 11 | nein | mittel | – | offen |
| 8a | F-10 | Testsprung +8 °C alarmiert, +3 °C nicht | 11 | nein | niedrig | – | offen |
| 8b | Q-06 | Testdatensatz (mindestens 10 Sprünge, 10 Lücken); Bericht "erkannt X von Y" und Fehlalarme pro Woche | 11 | nein | mittel | – | offen |
| 9a | F-21 | Szenarien-Liste mit Ursachen im Git; Szenarien 1 bis 3 als Skripte, auslösbar und rückgängig | 15 | nein | mittel | – | offen |
| 9b | F-21, (Q-09) | Szenarien 4 und 5; Speicher nur beobachtet | 15 | nein | niedrig | – | offen |
| 10 | F-22, F-23, Q-07, Q-08, R-07 | Agent und Prüfstand mit Trefferquote; nicht im Plan bis Juni, Entscheidung bei M2 | 16 | nein | **hoch** (T3) | – | offen |

`D` (README englisch, Architekturbild, Demo) ist keine Scheibe von Schritt 7, sondern Abschlussdokumentation, und steht deshalb nur im Backlog.

## Reihenfolge im MVP: Vorschlag und offene Entscheidung
Ich habe die Reihenfolge des Backlogs übernommen: 1a, 1b, 1c, 1d, 1e, 1f, 1g, 1h. Die beiden riskantesten Scheiben (1a, 1b) stehen vorn.

Einzige Abweichung von "riskant zuerst": 1c (Grafana, mittel) steht vor 1d (Datenbank, hoch). Das Backlog begründet es so: Hinweis und Namensnennung (R-01, R-02) sollen früh und sicher stehen. Ich lasse das so, es sei denn, du entscheidest anders.

## Zwischenstand
- Gerüst aus Schritt 6 vorhanden: Python-Gerüst, Dockerfile ohne root, `kind-config.yaml`, CI, Secret-Scan.
- Scheibe 1a ist fertig: Cluster läuft, R-05 belegt, Modul 1 bestanden. Zurückrollen: `kind delete cluster --name bergvision`.
- Scheibe 1b ist fertig: Sammler läuft als Pod und schreibt Temperaturen ins Log, Modul 2 bestanden. Zurückrollen: `kubectl delete -f k8s/collector-pod.yaml`.
- Scheibe 1c (12.12.2026): Grafana läuft mit Hinweis und Namensnennung, Bruch-Übung und Rückfragen bestanden, Modul 3 bestanden, nach `main` gemergt. Zurückrollen: `kubectl delete -f k8s/grafana.yaml -f k8s/grafana-startseite.yaml`.
- Scheibe 1d (Datenbank hinter einem Service, dazu Modul 4) fertig am 14.12.2026, nach `main` gemergt.
- Fund aus 1b (12.12.2026), vor 1d klären: Um 18:11 UTC stand der Wert für 18:10 noch auf `null`. Kommt er später, bliebe nach Regel S-3 (`ON CONFLICT DO NOTHING`) trotzdem `NULL` gespeichert. Ob er nachkommt, ist noch nicht geprüft.
- Nachgeprüft am 14.12.2026 (eine Anfrage): Der Wert für 12.12. 18:10 UTC ist jetzt da (-10,7 °C). GeoSphere hat ihn also nachgeliefert. Regel S-3 wird in Phase 2 von 1d neu entschieden.
- 1d, Phase 2 (14.12.2026): Plan bestätigt. Neu für S-3: Ein leerer Wert (`NULL`) darf später gefüllt werden, ein vorhandener wird nie überschrieben (in Teil 2 umsetzen, in `design.md` und `entscheidungen.md` nachtragen). Teil 1 (Datenbank, Service, Tabellen) übernommen (`f558f96`). Teil 2 (Sammler speichert) gegen die Datenbank geprüft und übernommen. Teil 3 (Image 0.3.0, Sammler-Pod speichert) übernommen; 3 zufällige Werte stimmen mit GeoSphere überein. Zurückrollen: `kubectl delete -f k8s/postgres.yaml -f k8s/postgres-schema.yaml`, Secret `postgres-zugang` löschen. Bruch-Übung und Rückfragen bestanden, Modul 4 bestanden.
- 1e (Namespace, ConfigMap, Secret): Teil 1 (Umzug nach `plattform`) übernommen (`f72246a`) und am 14.12.2026 ausgerollt: 7 Werte gespeichert, Startseite mit Hinweisen. Alte Objekte in `default` gelöscht. Teil 2 (Station als ConfigMap, Image 0.4.0) übernommen (`68db289`) und ausgerollt. Teil 3 (Secret-Vorlage in `k8s/beispiele/`) übernommen. Bruch-Übung und Rückfragen bestanden, Modul 5 bestanden. Protokolleinträge nachgetragen, Scheibe fertig. Am 14.12.2026 nach `main` gemergt (`f92a5df`).
- Nächste Scheibe: 1f (Datenbank als StatefulSet mit Volume), dazu Modul 6. Zurückrollen: `kubectl delete namespace plattform` (Werte und Secrets gehen verloren), dann den Stand von `main` anwenden.
- 1f, Phase 0 (15.12.2026): Wiederholung der Module 0 bis 5 laut Nutzer erledigt. Branch `scheibe/1f-statefulset` von `main` (`b1bc31b`) angelegt. Nicht committete Änderung an `LERNSTAND.md` (vom Nutzer) und `docs/architektur.pdf` (nicht im Git) liegen noch im Arbeitsordner. Cluster `kind-bergvision` läuft, Datenbank noch als Deployment ohne Volume.
- 1f, Phase 1 (15.12.2026): PV, PVC, StorageClass, StatefulSet erklärt. Vorhersage: a) neuer Pod heißt wieder `postgres-0` (richtig, Anzahl nicht genannt); b) nach Löschen von StatefulSet und Claim "gleich viele Werte" (falsch: `Delete`-Regel löscht die Daten, danach 0). Geprüft: PostgreSQL 18 schreibt nach `/var/lib/postgresql/18/docker`, im Cluster liegen gerade 9 Werte.
- 1f, Phase 2 (15.12.2026): Plan freigegeben, Verlust der 9 Werte beim Umbau akzeptiert. Teil 1: Manifest als StatefulSet mit `volumeClaimTemplates` (Pfad `/var/lib/postgresql`) plus Test auf den Pfad. Teil 2: Deployment löschen, ausrollen, Q-03 belegen, `docker stats`. Konzeptfrage: fester Name richtig; Irrtum "Deployment löschen löscht den Claim" korrigiert (eigentlicher Unterschied: nie zwei Pods gleichzeitig am selben Ordner). Prüffrage dazu offen, kommt in Phase 9.
- 1f, Teil 1, Phasen 3 bis 5 (15.12.2026): Test `tests/test_postgres_manifest.py` erst rot (2 failed), Manifest als StatefulSet, danach 26 Tests grün, ruff ohne Befund, Server-Dry-Run ok. Noch nicht committet, Review offen.
- 1f, Teil 1 übernommen (`1e73ce2`). Phase 7 (15.12.2026): Deployment `postgres` gelöscht, StatefulSet angewendet. `postgres-0` läuft, PVC `daten-postgres-0` `Bound`, PV mit `Delete`, `/var/lib/postgresql` ist eigener Mount (`/dev/sdd`), Schema auf leerem Volume angelegt. Sammlerlauf: 7 Werte. **Q-03 belegt:** `postgres-0` gelöscht (neue UID, gleicher Claim), danach weiter 7 Werte, Schema-Skript nicht erneut gelaufen. RAM (`docker stats`): kind-Node 1,93 GiB von 7,44 GiB (26 %); fremde Container (newsfeed, dapr) zusammen etwa 0,5 GiB. Zurückrollen: `git switch main`, `kubectl delete statefulset postgres -n plattform`, `kubectl apply -f k8s/postgres.yaml` (der Claim bleibt, bis er von Hand gelöscht wird).
- 1f, Phase 8 (15.12.2026): Nutzer hat zuerst die Zurückroll-Befehle ausgeführt. `git switch main` scheiterte an der nicht committeten `07-scheiben.md` (Lücke in meiner Anleitung), StatefulSet gelöscht und neu angewendet: Der Claim blieb und wurde wieder eingehängt. Bruch: Claim gelöscht → `Terminating`, solange der Pod ihn nutzt; Pod gelöscht → altes PV `Released`, dann gelöscht; neuer Claim gleichen Namens mit neuem PV (`pvc-51b4…`), Pod kurz `Pending` ("does not have a host assigned"), danach 0 Werte. Vorhersage: gleicher Name richtig, "derselbe Claim" falsch, Anzahl offen. Wiederhergestellt: ein Sammlerlauf, 7 Werte.
- 1f, Phase 9 (15.12.2026): Rückfragen bestanden (Deployment beim Update, Claim löschen = Datenverlust, Cluster löschen = Daten weg; welches Objekt löscht, nicht selbst genannt). Modul 6 bestanden. README, ADR 0002 (RAM: PostgreSQL 43 MB), Lernstand und Tagebuch nachgezogen. Offen: Protokolleintrag des Nutzers zu `1e73ce2`, Doku-Commit, Merge nach `main`.
- 1f am 15.12.2026 nach `main` gemergt (`21aedd6`), auf `main` 26 Tests grün, ruff ohne Befund. Protokolleintrag des Nutzers zu `1e73ce2` noch offen.
- Nächste Scheibe: 1g (Sammler als CronJob alle 10 min), dazu Modul 7.
- 1g, Phase 0 (16.12.2026): `main` sauber, Branch `scheibe/1g-cronjob` von `main` (`43c9b88`) angelegt. Cluster `kind-bergvision` läuft: `postgres-0`, Grafana, alter Sammler-Pod `collector` (`Completed`, 21 h alt). Sammler endet bei Fehler mit Exit-Code 1, sonst 0.
- 1g, Phase 1 (17.12.2026): Job und CronJob erklärt (Kette CronJob → Job → Pod, `backoffLimit`, `activeDeadlineSeconds`, `concurrencyPolicy`, `startingDeadlineSeconds`, History-Grenzen). Vorhersage bei 429 mit Standardwerten: "neuer Sammler wird losgeschickt" (richtig; dass der Job das tut, mit 10 s, 20 s, 40 s … Wartezeit, bis zu 6-mal, nicht genannt). R-03: "nach 6 fehlgeschlagenen Läufen am Limit" (halb richtig: schon *ein* fehlgeschlagener Lauf macht bis zu 7 Anfragen in etwa 11 min, und die Wiederholung nach 10 s ist genau das verbotene sofortige Wiederholen).
- 1g, Phase 2 (17.12.2026): Plan vorgelegt (CronJob `*/10`, `backoffLimit: 0`, `activeDeadlineSeconds: 300`, `Forbid`, `startingDeadlineSeconds: 300`, History 3/3; Q-02 per `hostAliases` auf `127.0.0.1`). Konzeptfrage richtig (60-min-Fenster holt nach). Frage "was siehst du nach 35 min": 1 CronJob richtig, alter Pod weg richtig; "4 Jobs" halb richtig (History-Grenze lässt 3 stehen), Pods "ready" falsch (`Completed`, `0/1`). Plan am 17.12.2026 freigegeben.
- 1g, Teil 1, Phasen 3 bis 5 (17.12.2026): Test `tests/test_collector_cronjob.py` erst rot (4 failed, Datei fehlt). `k8s/collector-pod.yaml` per `git mv` zu `k8s/collector-cronjob.yaml`, als CronJob umgeschrieben. Danach 1 failed durch Fehler im Test selbst (Hilfsfunktion las nur bis zum Leerzeichen), korrigiert. 30 Tests grün, ruff ohne Befund, Server-Dry-Run ok. Gegenprobe: `backoffLimit: 6` macht den Test rot. Noch nicht committet, Review offen.
