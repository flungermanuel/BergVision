# Lernplan: Kubernetes von null, mit der Berg-Datenplattform

Jedes Modul folgt dem Ablauf aus `CLAUDE.md`: Erklärung, Vorhersage, Umsetzung, Bruch-Übung, Rückfrage, Festhalten.
Jedes Modul ist erst fertig, wenn ich die Prüffragen in eigenen Worten beantworten kann.

## Teil A: Grundlagen

### Modul 0: Container und Docker
- **Konzept:** Was ist ein Container, was ein Image, wie unterscheidet sich das von einer virtuellen Maschine?
- **Im Projekt:** Der Datensammler (ein kleines Programm, das Wetterdaten holt) wird in ein Image verpackt.
- **Praxis:** Ein Image bauen, einen Container starten, Logs lesen, Container löschen.
- **Bruch-Übung:** Container stoppen und neu starten. Was bleibt erhalten, was nicht?
- **Prüffragen:** Warum läuft ein Container überall gleich? Was passiert mit Daten, die im Container gespeichert werden?

### Modul 1: Was ist Kubernetes und wie ist es aufgebaut?
- **Konzept:** Warum reicht Docker nicht? Cluster, Node, API-Server, Scheduler, kubelet, etcd. Das Prinzip Soll-Zustand gegen Ist-Zustand.
- **Im Projekt:** Lokaler Cluster mit kind oder k3d als Übungsumgebung.
- **Praxis:** Cluster aufsetzen, `kubectl get nodes`, die Systemkomponenten ansehen.
- **Bruch-Übung:** Cluster neu erstellen. Wie lange dauert es, was geht verloren?
- **Prüffragen:** Wer entscheidet, auf welchem Node ein Container läuft? Was ist der API-Server?

### Modul 2: Pod
- **Konzept:** Die kleinste Einheit in Kubernetes: ein oder mehrere Container, die zusammengehören.
- **Produktion:** Pods werden fast nie einzeln erstellt, sondern über höhere Objekte.
- **Im Projekt:** Der Sammler läuft in einem Pod.
- **Praxis:** Pod per YAML erstellen, `describe`, Logs, in den Pod hineinschauen.
- **Bruch-Übung:** Pod löschen. Kommt er zurück? Warum nicht?
- **Prüffragen:** Warum arbeitet man nicht direkt mit Pods? Was ist der Unterschied zu einem Container?

### Modul 3: Deployment und ReplicaSet
- **Konzept:** "Ich will N Kopien", Kubernetes hält diesen Zustand. Rolling Updates.
- **Im Projekt:** Die API der Plattform läuft als Deployment mit mehreren Kopien.
- **Praxis:** Deployment erstellen, skalieren, ein Update ausrollen, zurückrollen.
- **Bruch-Übung:** Pod abschießen, Image-Namen falsch schreiben. Was zeigt `kubectl` dann?
- **Prüffragen:** Wer startet den gelöschten Pod neu? Was ist ein ReplicaSet?

### Modul 4: Service und Netzwerk
- **Konzept:** Pods kommen und gehen, ihre Adressen ändern sich. Ein Service ist eine stabile Adresse davor. DNS im Cluster.
- **Im Projekt:** Die API erreicht die Datenbank über einen Service-Namen.
- **Praxis:** Service anlegen, von einem Pod aus einen anderen per Namen erreichen, Ingress/Port-Forward für das Dashboard.
- **Bruch-Übung:** Label im Service falsch setzen. Warum kommt keine Verbindung zustande?
- **Prüffragen:** Warum nicht einfach die Pod-Adresse verwenden? Was macht ein Label-Selektor?

### Modul 5: Konfiguration, Secrets, Namespaces
- **Konzept:** Konfiguration vom Image trennen. ConfigMap, Secret, Namespace.
- **Im Projekt:** Datenbank-Zugang als Secret, Stationsliste als ConfigMap, Namespaces für `plattform` und `monitoring`.
- **Bruch-Übung:** ConfigMap ändern. Übernimmt der Pod die Änderung sofort?
- **Prüffragen:** Warum sind Secrets nicht automatisch sicher? Wofür Namespaces?

## Teil B: Berg-Datenplattform

### Modul 6: Persistenz (Volumes, StatefulSet)
- **Konzept:** Pods sind flüchtig, Datenbanken nicht. PersistentVolume, PersistentVolumeClaim, StatefulSet.
- **Im Projekt:** Zeitreihen-Datenbank behält Daten nach Neustart.
- **Bruch-Übung:** Datenbank-Pod löschen. Sind die Daten noch da? Und wenn man den Claim löscht?

### Modul 7: Job und CronJob
- **Konzept:** Aufgaben, die laufen und enden, und zeitgesteuerte Aufgaben.
- **Im Projekt:** Der Sammler holt alle 10 Minuten Daten von GeoSphere (Anfragelimit beachten) und vom LWD.
- **Bruch-Übung:** Die Quelle liefert einen Fehler. Wie verhält sich der Job (Wiederholungen, Fehlerzähler)?

### Modul 8: Ressourcen und Gesundheitsprüfungen
- **Konzept:** requests und limits (CPU, Speicher), liveness und readiness probes.
- **Produktion:** Wie Kubernetes kranke oder überlastete Anwendungen erkennt und behandelt.
- **Bruch-Übung:** Speicherlimit zu klein setzen (OOMKilled), Probe absichtlich fehlschlagen lassen.

### Modul 9: Pakete schnüren (Helm oder Kustomize)
- **Konzept:** Wie man viele YAML-Dateien wiederverwendbar macht.
- **Im Projekt:** Die gesamte Plattform lässt sich mit einem Befehl installieren.

### Modul 10: Monitoring (Prometheus und Grafana)
- **Konzept:** Metriken, Scraping, Dashboards. Der erste Kontakt mit Observability.
- **Im Projekt:** Überwachung der Plattform selbst (CPU, Speicher, Fehler) und Dashboard für Schnee und Wetter.

### Modul 11: Alarme und Anomalieerkennung
- **Konzept:** Schwellwerte gegen statistische Erkennung. Was ist eine Anomalie?
- **Im Projekt:** Ausreißer in den Rohdaten, ausgefallene Stationen, Neuschnee-Alarm.
- **Prüfstand:** Mit bekannten, künstlich eingebauten Fehlern messen, wie viele erkannt werden.

## Teil C: Mini-Dynatrace

### Modul 12: Die Kubernetes-API von Hand
- **Konzept:** REST, Ressourcentypen (Gruppe, Version, Art), watch.
- **Praxis:** `kubectl proxy` und `curl`, dann dasselbe mit der Python-Bibliothek. Ein Skript, das bei Änderungen etwas meldet.

### Modul 13: Controller und eigene Ressourcentypen (CRD)
- **Konzept:** Die Schleife beobachten, vergleichen, handeln. Operatoren.
- **Im Projekt:** Ein Controller, der pro Datenquelle automatisch Sammler anlegt und am Leben hält.

### Modul 14: OpenTelemetry
- **Konzept:** Metriken, Logs und Traces. Eine Anfrage durch mehrere Dienste verfolgen.
- **Im Projekt:** Alle Dienste der Plattform senden Telemetrie.

### Modul 15: Chaos Engineering
- **Konzept:** Fehler absichtlich auslösen, um zu sehen, ob man sie bemerkt und versteht.
- **Im Projekt:** Sammler hängt, Datenbank langsam, Pod stürzt ab. Eine Liste von Szenarien mit bekannter Ursache.

### Modul 16: SRE-Agent
- **Konzept:** Ein Agent mit Werkzeugen (Metriken, Logs, Pod-Status) untersucht eine Störung und vermutet die Ursache.
- **Im Projekt:** Läuft lokal mit Ollama. Prüfstand: Wie oft nennt er in den Chaos-Szenarien die richtige Ursache?
- **Entwurfsfragen (meine Entscheidungen):** Welche Werkzeuge bekommt er, was darf er ändern, was nur lesen?

## Abschluss: Dokumentation für Bewerbungen
- Architekturdiagramm, kurze Begründungen der wichtigsten Entscheidungen, Ergebnisse des Prüfstands (Trefferquote des Agenten), Nachweis der Chaos-Szenarien.
