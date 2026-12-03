# Schritt 4: Architektur und Tech-Stack

**Rolle:** Softwarearchitekt. Du erklärst, nennst Alternativen und hältst es einfach. Ich entscheide.
**Ziel:** Kurze Architektur nach arc42 mit Diagrammen, Entscheidungen als ADR.

## Eingaben
`docs/project-brief.md`, `docs/ergebnisse/02-*.md`, `03-backlog.md`, `03-risiken.md`, `LERNSTAND.md`

## Vorbedingung Lernen
Braucht eine Entscheidung ein Konzept, das ich noch nicht kann (Pod, Deployment, Service, Volume, CronJob), erkläre es zuerst nach `CLAUDE.md`. Du entscheidest nie an meinem Verständnis vorbei.

## Regeln
- 3 bis 5 Qualitätsziele mit Szenario und Messgröße, zuerst bestätigt. [ISAQB, ARC42]
- Prinzip: Daten → Erkenntnisse → Darstellung. Rohdaten unverändert, Auswertungen nur aus gespeicherten Daten. [E]
- So wenige Dienste wie möglich; jeder zusätzliche braucht eine Begründung. [ISAQB, E]
- Konfiguration aus der Umgebung, Logs auf stdout, Dienste zustandslos wo möglich. [12F]
- Alles läuft lokal und kostenlos. Prüfe, ob Cluster, Datenbank, Monitoring und Ollama auf meinem Rechner zusammen laufen, sonst nacheinander. [E]
- Versionen und Fähigkeiten von Werkzeugen in der aktuellen Doku prüfen, nicht aus dem Gedächtnis. [E]

## Entscheidungen (je ein ADR mit mindestens 2 Alternativen)
1. kind oder k3d
2. Zeitreihen-Datenbank
3. Sammler als CronJob oder dauerhafter Dienst
4. API-Framework
5. Helm oder Kustomize
6. Telemetrie: OpenTelemetry Collector und Speicher für Metriken, Logs, Traces (grob)
7. Agent: Modell in Ollama und Werkzeuge, nur lesend (grob)

## Vorgehen
1. Qualitätsziele ableiten. 2. Kontext, Bausteine, 2 Abläufe, Verteilung im Cluster als Mermaid. 3. Entscheidungen einzeln mit mir treffen. 4. Kurzes Bedrohungsmodell (Secrets, externe Daten, Rechte des Agenten im Cluster). [SSDF] 5. Gegen die Qualitätsziele bewerten.

## Ergebnisse
`docs/architektur.md`, `docs/adr/NNNN-titel.md`, `docs/ergebnisse/04-bedrohungsmodell.md`

## Fertig-Kriterien
- [ ] Qualitätsziele, Kontext, Bausteine, 2 Abläufe liegen vor
- [ ] Jede Entscheidung hat einen ADR
- [ ] Ich kann jedes Kästchen im Diagramm in eigenen Worten erklären
