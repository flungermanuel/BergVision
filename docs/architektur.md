# Architektur BergVision (nach arc42, gekürzt)

Stand: 06.12.2026 (Schritt 4). Entscheidungen als ADR in `docs/adr/`, Bedrohungsmodell in `docs/ergebnisse/04-bedrohungsmodell.md`.

**Leitprinzip:** Daten → Erkenntnisse → Darstellung. Rohdaten werden unverändert gespeichert; Auswertungen (Dashboard, Alarme, Agent) lesen nur gespeicherte Daten, nie direkt die Quelle.

## 1 Qualitätsziele
Reihenfolge = Wichtigkeit. Bestätigt am 05.12.2026.

| # | Ziel | Szenario | Messgröße |
|---|---|---|---|
| QZ-1 | Verständlichkeit | Im Gespräch zeigt jemand auf ein Kästchen im Diagramm und fragt, was es tut. | Ich erkläre jedes Kästchen in eigenen Worten; jeder Dienst über das Minimum hat eine schriftliche Begründung. |
| QZ-2 | Datentreue | GeoSphere liefert einen Wert oder `null`. | 3 Stichproben stimmen exakt mit der API; `null` nie als 0 gespeichert (F-02, F-03). |
| QZ-3 | Robustheit | Quelle 30 min weg, oder Datenbank-Pod gelöscht. | Gespeicherte Daten bleiben; nach Rückkehr der Quelle neue Werte ≤ 20 min (Q-02, Q-03). |
| QZ-4 | Beobachtbarkeit | Der Sammler liefert nicht mehr. | Alarm spätestens 40 min nach dem letzten Wert (Q-05, F-12). |
| QZ-5 | Sparsamkeit | Alles läuft gleichzeitig auf dem Laptop. | ≤ 12 GB RAM, nur beobachtet (Q-09, E-10). |

## 2 Kontext
Wer und was spricht von außen mit BergVision?

```mermaid
flowchart LR
    geo["GeoSphere Data Hub<br/>(TAWES, 10-min-Werte)"]
    ich["Ich im Browser<br/>(Tourengeher und Betreiber)"]
    agent["SRE-Agent + Ollama<br/>(auf dem Laptop, Etappe 3)"]
    bv["BergVision<br/>(kind-Cluster, 1 Node)"]

    bv -- "holt Messwerte, ≤ 12 Anfragen/h" --> geo
    ich -- "Dashboard, API, Alarme<br/>über Port-Forward" --> bv
    agent -- "liest Metriken, Logs, Pod-Status<br/>(nur lesend)" --> bv
```

| Partner | Was fließt | Regel |
|---|---|---|
| GeoSphere Data Hub | Messwerte als GeoJSON, ohne Schlüssel | Anfragelimit (R-03), einzige Quelle (R-04), Namensnennung (R-01) |
| Ich im Browser | Dashboard (Grafana), API (`/docs`), Alarm-Übersicht | nur von meinem Laptop, kein Internetzugang (Nicht-Ziel) |
| SRE-Agent + Ollama | Abfragen an Prometheus und Kubernetes | nur lesen (R-07); läuft nur während einer Untersuchung |

## 3 Bausteine
Was läuft im Cluster, und wer spricht mit wem? Gestrichelt = Etappe 2 oder später.

```mermaid
flowchart TB
    geo["GeoSphere"]
    browser["Browser"]
    agent["Agent + Ollama"]

    subgraph cluster["kind-Cluster"]
        subgraph plattform["Namespace plattform"]
            sammler["Sammler<br/>CronJob, alle 10 min<br/>(Python)"]
            aufr["Aufräumen 90 Tage<br/>CronJob, täglich"]
            db[("PostgreSQL 18<br/>StatefulSet + Volume")]
            api["API<br/>Deployment (FastAPI)"]
            grafana["Grafana<br/>Deployment"]
        end
        subgraph monitoring["Namespace monitoring"]
            prom["Prometheus<br/>Deployment + Volume"]
        end
    end

    sammler -- "holt Werte" --> geo
    sammler -- "schreibt Rohwerte" --> db
    aufr -- "löscht > 90 Tage" --> db
    api -- "liest" --> db
    grafana -- "liest Wetterdaten" --> db
    grafana -. "liest Plattform-Metriken" .-> prom
    sammler -. "schickt Metriken (OTLP, Push)" .-> prom
    api -. "schickt Metriken (OTLP, Push)" .-> prom
    browser -- "Port-Forward" --> grafana
    browser -- "Port-Forward" --> api
    agent -. "liest" .-> prom
    agent -. "liest Pods und Logs" .-> cluster
```

| Baustein | Aufgabe | Kubernetes-Objekt | ADR / Anforderung | Ab Scheibe |
|---|---|---|---|---|
| Sammler | holt Messwerte, speichert sie unverändert, `null` als fehlend; schickt eigene Metriken | CronJob | 0003, F-01–F-03, R-03 | 1b (Pod), 1g (CronJob) |
| PostgreSQL | speichert Messwerte dauerhaft | StatefulSet, Service, PersistentVolumeClaim, Secret | 0002, Q-03 | 1d, 1f |
| Grafana | zeigt Verlauf, Hinweis "kein Warndienst", Namensnennung; Dashboards und Datenquellen als Dateien im Git, beim Start geladen (Provisioning), daher kein Volume | Deployment, Service, ConfigMap | F-04, R-01, R-02 | 1c, 1h |
| API | letzte Werte einer Station als JSON | Deployment, Service | 0004, F-08 | 4 |
| Aufräumen | löscht Werte älter als 90 Tage | CronJob | 0002, Q-04 | 5 |
| Prometheus | speichert Plattform-Metriken, wertet Alarmregeln aus | Deployment, Service, Volume | 0006, F-12, F-20 | 6b |
| Konfiguration | Stationsliste, Adressen | ConfigMap | F-06 | 1e |

**Begründung für jeden Dienst (QZ-1):** Sammler, Datenbank und Grafana sind das Minimum für das MVP. API (F-08, Soll) und Aufräumen (Q-04, Soll) stehen auf der Cut-Liste. Prometheus ist für Etappe 2 nötig (F-12). Bewusst **nicht** dabei: OTel Collector (ADR 0006), Pushgateway, Log- und Trace-Speicher, Ingress (Zugriff per Port-Forward).

**Zustand (wo liegen Daten?):** Nur PostgreSQL und Prometheus haben ein Volume. Sammler, Aufräumen und API sind zustandslos. Grafana hat zwar eine kleine interne Datenbank, aber alles Wichtige (Dashboard, Datenquellen) kommt per Provisioning aus dem Git; im Browser zusammengeklickte Änderungen gehen beim Neustart verloren (entschieden 06.12.2026).

**Offen (nicht entschieden):**
- Wo die Alarmregeln laufen (Prometheus oder Grafana). "Station fehlt" betrifft Wetterdaten in PostgreSQL, nicht Plattform-Metriken. Entscheidung in Scheibe 7.
- Ob Grafana in `plattform` oder `monitoring` steht. Vorschlag oben: `plattform`, weil es vor allem die Wetterdaten zeigt.

## 4 Abläufe

### Ablauf 1: Ein Sammler-Lauf (alle 10 Minuten)
```mermaid
sequenceDiagram
    participant K as Kubernetes
    participant S as Sammler-Pod
    participant G as GeoSphere
    participant D as PostgreSQL
    participant P as Prometheus

    K->>S: startet Pod (CronJob, alle 10 min)
    S->>G: 1 Anfrage für alle Stationen
    alt Antwort OK
        G-->>S: GeoJSON mit Werten (einzelne evtl. null)
        S->>D: speichert Station, Parameter, Messzeit, Abrufzeit, Wert (null = fehlend)
        S->>P: Metriken: Lauf erfolgreich, Zeit des Erfolgs
    else Fehler oder 429
        G-->>S: Fehler
        S->>P: Metrik: Lauf fehlgeschlagen
        Note over S: kein zweiter Versuch im selben Lauf (R-03)
    end
    S->>S: beendet sich (Status Completed oder Failed)
```

### Ablauf 2: Ausfall wird bemerkt und untersucht (Etappe 2 und 3)
```mermaid
sequenceDiagram
    participant C as Chaos-Skript
    participant S as Sammler
    participant P as Prometheus
    participant I as Ich
    participant A as Agent + Ollama
    participant K as Kubernetes-API

    C->>S: löst bekannten Fehler aus (z. B. falsche Adresse)
    S-->>P: keine Erfolgs-Metrik mehr
    P->>P: Alarmregel greift nach 30–40 min (Q-05)
    I->>P: sehe Alarm in der Oberfläche (F-11)
    I->>A: starte Untersuchung
    A->>P: Werkzeug 1: Metriken abfragen
    A->>K: Werkzeug 2: Logs lesen
    A->>K: Werkzeug 3: Pod-Status prüfen
    A-->>I: Ursachenvermutung mit Begründung
    Note over A,K: nur lesend, Löschversuch → "forbidden" (R-07)
```

## 5 Verteilung
Was läuft wo auf meinem Laptop?

```mermaid
flowchart TB
    subgraph laptop["Laptop: Windows 11, 15,4 GB RAM"]
        subgraph docker["Docker Desktop (WSL 2)"]
            subgraph node["Docker-Container = kind-Node"]
                pods["alle Pods aus Abschnitt 3"]
                pv[("Volumes:<br/>PostgreSQL, Prometheus")]
            end
        end
        ollama["Ollama + Agent-Skript<br/>(nur während einer Untersuchung)"]
        browser["Browser"]
        kubectl["kubectl port-forward"]
    end
    browser --> kubectl --> pods
    ollama --> pods
```

**Wichtig:** Die Volumes liegen *im* kind-Node-Container. Sie überleben einen Pod-Neustart (Q-03), aber **nicht** das Löschen des Clusters (`kind delete cluster`). Das ist für ein Lernprojekt in Ordnung; echte Daten kann GeoSphere jederzeit erneut liefern (Rückblick auf vergangene Tage ist über die API möglich, beim Bau prüfen).

**RAM:** nicht gemessen. Messpunkte: Scheibe 1f (Cluster + PostgreSQL + Grafana), 6b (+ Prometheus), Ollama-Test (Modell allein). Reicht es nicht, laufen Teile nacheinander (Risiko T1).

## 6 Entscheidungen
| ADR | Thema | Ergebnis |
|---|---|---|
| [0001](adr/0001-lokaler-cluster-kind.md) | Lokaler Cluster | kind |
| [0002](adr/0002-datenbank-postgresql.md) | Datenbank | PostgreSQL 18 |
| [0003](adr/0003-sammler-als-cronjob.md) | Sammler | CronJob |
| [0004](adr/0004-api-fastapi.md) | API-Framework | FastAPI |
| [0005](adr/0005-nur-yaml-dateien.md) | Paketierung | nur YAML, kein Helm/Kustomize |
| [0006](adr/0006-telemetrie-otlp-direkt.md) | Telemetrie | OTel-Metriken direkt an Prometheus, Logs per `kubectl logs`, keine Traces |
| [0007](adr/0007-agent-grob.md) | Agent | Skript auf dem Laptop, eigene Nur-Lese-Rolle, Modell nach Ollama-Test |

## 7 Bewertung gegen die Qualitätsziele
| Ziel | Wie die Architektur es stützt | Schwachstelle / offen |
|---|---|---|
| QZ-1 Verständlichkeit | 5 Dienste im Cluster (2 davon streichbar), kein Collector, kein Helm, Standard-Kubernetes (kind) | Prüfung: Ich erkläre jedes Kästchen (Fertig-Kriterium Schritt 4) |
| QZ-2 Datentreue | Rohwerte unverändert in einer Tabelle, `NULL` = fehlend, Abrufzeit gespeichert | Prüfung erst beim Bau (1b, 1d) |
| QZ-3 Robustheit | Volume für PostgreSQL; CronJob: ein hängender Lauf blockiert nicht die nächsten | Daten überleben kein Löschen des Clusters; Wiederholung nach Quellenausfall erst im nächsten Lauf (≤ 10 min) |
| QZ-4 Beobachtbarkeit | Sammler schickt Erfolg/Fehler per OTLP; Alarm in der Oberfläche | Metriken kurzlebiger Pods ungeprüft (ADR 0006); Ort der Regel "Station fehlt" offen |
| QZ-5 Sparsamkeit | kein Collector, kein Log-/Trace-Speicher, Ollama nur bei Bedarf | kind braucht vermutlich mehr RAM als k3d; nichts gemessen |
