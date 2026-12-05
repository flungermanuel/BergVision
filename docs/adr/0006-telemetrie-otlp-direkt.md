# ADR 0006: Telemetrie – OpenTelemetry-Metriken direkt an Prometheus

- **Status:** angenommen (grob; Details beim Bau in Etappe 2)
- **Datum:** 06.12.2026
- **Betrifft:** F-12, F-20, Q-05, QZ-1, QZ-4, QZ-5; Brief Abschnitt 4 und 8

## Kontext
Vom Brief schon festgelegt: Logs nur über `kubectl logs` (kein eigener Log-Speicher), keine Traces vor Abschluss von Etappe 3, kein eigener Telemetrie-Sammeldienst. Offen war: Wie kommen die Metriken zu Prometheus? Prometheus holt Metriken normalerweise ab (Pull). Der Sammler ist ein CronJob (ADR 0003) und nach wenigen Sekunden beendet, kann also nicht abgefragt werden; er muss seine Metriken selbst schicken (Push).

## Möglichkeiten (Doku geprüft 06.12.2026; Prometheus 3.16.0, OTel Collector 0.166.0)
| | A: OTLP direkt an Prometheus | B: OTLP → Collector → Prometheus | C: Pushgateway |
|---|---|---|---|
| Zusätzliche Dienste | 0 | 1 | 1 |
| F-20 (OpenTelemetry) | ja | ja | nein |
| Doku | Empfang mit `--web.enable-otlp-receiver`, Pfad `/api/v1/otlp/v1/metrics`; für kleine Umgebungen "ohne Collector" brauchbar | empfohlen bei vielen Diensten: Wiederholen, Bündeln, Filtern | nur für Batch-Jobs; vergisst Werte nie, einzelne Fehlerstelle |
| Brief | passt | widerspricht "kein eigener Sammeldienst" | widerspricht F-20 |

## Entscheidung
**A:** Sammler und API schicken Metriken mit dem OpenTelemetry-SDK per OTLP direkt an Prometheus. Kein Collector, kein Pushgateway.

## Begründung
**In meinen Worten:** Der Collector bringt uns keinen Vorteil, deshalb A, um uns einen Dienst zu sparen.

Dazu (von der KI): Die Vorteile des Collectors (Wiederholen, Bündeln, Filtern) lohnen sich erst bei vielen Diensten; bei zwei Diensten auf einem Laptop nicht (QZ-1, QZ-5).

## Folgen
- Prometheus braucht den Schalter `--web.enable-otlp-receiver`.
- **Unsicher, beim Bau prüfen (Scheibe 6b/6c):**
  - Der kurzlebige Sammler-Pod muss seine Metriken vor dem Beenden ausdrücklich abschicken, sonst gehen sie verloren.
  - Jeder Lauf ist ein neuer Prozess, Zähler starten bei 0. Möglicherweise ist "Zeit des letzten Erfolgs" (Wert wird überschrieben) robuster als ein Zähler.
- **Backlog-Vorschlag (Entscheidung in Schritt 5 oder 6):** 6b ("direkt") und 6c ("über OpenTelemetry statt direkt") zusammenlegen, weil der Sammler von Anfang an über OTel schickt.
- Ausweg: Ein Collector lässt sich später dazwischenschalten; im Sammler ändert sich nur die Zieladresse.

## Quellen
- https://prometheus.io/docs/guides/opentelemetry/
- https://prometheus.io/docs/practices/pushing/
- https://opentelemetry.io/docs/collector/
- https://github.com/prometheus/prometheus/releases , https://github.com/open-telemetry/opentelemetry-collector-releases/releases
(alle abgerufen 06.12.2026)
