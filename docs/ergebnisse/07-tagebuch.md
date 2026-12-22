# Schritt 7: Tagebuch
Drei Zeilen pro Scheibe: was, warum, gelernt.

## 1a: Cluster mit einem Node (12.12.2026)
- **Was:** kind-Cluster aus `cluster/kind-config.yaml` erstellt; ein Node, `Ready`, Kubernetes v1.37.0. Node gestoppt und gestartet, einen `coredns`-Pod gelöscht.
- **Warum:** Alles Weitere läuft in diesem Cluster; ob er unter Windows läuft, war ein großes Risiko (T4).
- **Gelernt:** `Ready` ist die letzte gespeicherte Meldung: Direkt nach dem Neustart stand es schon da, obwohl mehrere Pods noch nicht bereit waren. Ein gelöschter Pod wird durch einen neuen mit anderem Namen ersetzt.

## 1b: Sammler läuft einmal als Pod (12.12.2026)
- **Was:** Der Sammler holt die Temperatur von Obergurgl und schreibt sie ins Log; Image 0.2.0 per `kind load`, Pod aus `k8s/collector-pod.yaml`. Gebrochen mit falschem Image-Namen.
- **Warum:** Erster echter Messwert, und zeigt früh, ob die Quelle so liefert wie erwartet (T2).
- **Gelernt:** Ein einzelner Pod wird nicht ersetzt. Der Node hat ein eigenes Image-Lager. Der neueste Wert kann beim Abruf noch fehlen.

## 1c: Grafana mit Pflichthinweisen (12.12.2026)
- **Was:** Grafana 13.4.0 als Deployment, Startseite aus einer ConfigMap, Ansehen ohne Login. Gebrochen durch Löschen der ConfigMap; skaliert und zurückgerollt.
- **Warum:** Die Hinweise "Kein Warndienst" und die Namensnennung sind Pflicht und stehen jetzt früh.
- **Gelernt:** Ein laufender Pod behält seine Datei, ein neuer startet ohne die ConfigMap nicht. `apply` überschreibt Änderungen von Hand. `1/1` heißt ohne Gesundheitsprüfung nur, dass der Container läuft.

## 1d: Werte in der Datenbank (14.12.2026)
- **Was:** PostgreSQL 18.7 als Deployment hinter dem Service `postgres`, noch ohne Volume; der Sammler-Pod (0.3.0) speichert seine Werte. Gebrochen: Datenbank-Pod gelöscht; fremder Pod mit dem Label `app: postgres`.
- **Warum:** Ohne gespeicherte Werte gibt es kein Diagramm; die Anbindung war ein großes Risiko (T5).
- **Gelernt:** Der Service wählt nur nach dem Label. Ohne Volume sind die Daten mit dem Pod weg, und der Sammler holt nur die letzte Stunde nach.

## 1e: Namespace, ConfigMap, Secret (14.12.2026)
- **Was:** Alles in den Namespace `plattform` verschoben; die Station kommt aus der ConfigMap `collector-config` (Image 0.4.0); Secret-Vorlage in `k8s/beispiele/`. Gebrochen: unbekannte Station `99999`.
- **Warum:** Konfiguration gehört nicht ins Image und Passwörter nicht ins Git (R-06).
- **Gelernt:** Secrets und kurze Service-Namen gelten nur im eigenen Namespace. Ein Pod liest die ConfigMap beim Start, und nur das, was per `apply` im Cluster liegt.

## 1f: Datenbank als StatefulSet mit Volume (15.12.2026)
- **Was:** PostgreSQL als StatefulSet `postgres` mit Claim `daten-postgres-0` an `/var/lib/postgresql`; Q-03 belegt (7 Werte vor und nach dem Löschen von `postgres-0`). Gebrochen: Claim gelöscht.
- **Warum:** Ohne Volume waren die Werte mit jedem Pod weg (Q-03); ein Deployment hätte beim Update zwei Datenbanken an denselben Dateien.
- **Gelernt:** Die Daten gehören zum PV, nicht zum Pod und nicht zum Namen. Pod oder StatefulSet löschen ist harmlos, den Claim löschen nicht: Die Regel `Delete` räumt das PV mit ab.

## 1g: Sammler als CronJob (17.12.2026)
- **Was:** Der Sammler-Pod wurde zum CronJob `collector` (alle 10 min, `backoffLimit: 0`, `activeDeadlineSeconds: 300`, `Forbid`, `startingDeadlineSeconds: 300`). F-01, F-02, R-03 und Q-02 belegt. Gebrochen: GeoSphere per `hostAliases` 30 min unerreichbar; ungeplant dazu eine Stunde Standby.
- **Warum:** F-01 verlangt einen Lauf alle 10 Minuten; mit den Standardwerten hätte Kubernetes einen fehlgeschlagenen Lauf bis zu 6-mal wiederholt und R-03 verletzt.
- **Gelernt:** CronJob → Job → Pod. `Forbid` ist erst mit einer Zeitgrenze sicher. Übersprungene Läufe sind leise, und ein Ausfall über 60 min hinterlässt eine Lücke. `kubectl apply` entfernt keine Felder, die per `patch` dazukamen.

## 1h: Grafana liest aus der Datenbank (gebaut 22.12.2026, noch nicht fertig)
- **Was:** Leserolle `grafana_leser`, Datenquelle als Datei, Temperaturkurve der letzten 24 h und Datenalter auf der Startseite. F-04, R-01 und R-02 belegt, Q-01 mit 1 von 3 Stichproben. Gebrochen: Datenbank kurz abgeschaltet; ungeplant antwortete GeoSphere stundenlang nicht.
- **Warum:** Erst mit der Anzeige geht das MVP von der Quelle bis zum Bildschirm. Nur lesen darf Grafana, weil das Dashboard ohne Login offen ist.
- **Gelernt:** `Running` heißt nicht, dass die Daten stimmen: Mit falschem Passwort läuft der Pod, nur die Kurve fehlt. Bei einem Ausfall fehlen Zeilen ganz, das muss die Kurve als Lücke zeigen. Eine Behauptung der KI (Plugin nicht im Image) war falsch und fiel erst im Versuch auf.
