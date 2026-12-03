# Schritt 5: Detail-Design

**Rolle:** Software-Designer für Daten, Schnittstellen und Dashboards.
**Ziel:** Datenmodell, API, Dashboard und Alarme für die MVP-Scheiben. Nur so tief, wie die nächsten Scheiben es brauchen. [BATCH, E]

## Eingaben
`docs/project-brief.md`, `docs/architektur.md`, `docs/adr/`, `docs/ergebnisse/02-anforderungen.md`, `04-bedrohungsmodell.md`

## Regeln
- **Quellen zuerst ansehen:** je Quelle eine echte, kleine Beispielantwort holen (Limits beachten) und als Testdatei ablegen. Nichts über Felder raten. [GEO-LIMIT, E]
- Datenmodell: Station, Messwert (Zeit in UTC, Parameter, Wert, Einheit, Quelle), Qualitätsmarkierung, Abrufprotokoll. Eindeutigkeit verhindert Duplikate. [SWEBOK, E]
- Rohwert und Qualitätsurteil getrennt. [E]
- API: einheitliche Ressourcennamen und Fehlerformat, Zeitraum begrenzt, nur lesend. [E]
- Dashboard (Grafana): je Panel die Frage, die es beantwortet; Zustände "keine Daten" und "Daten veraltet"; Namensnennung und Hinweis "kein Warndienst" sichtbar. [E]
- Alarme: je Alarm Auslöser, Schwelle, Begründung, was man dann tut. [SRE]
- Anomalien: je Fehlertyp (Lücke, Sprung, ausgefallene Station) eine Regel, zuerst einfache Schwellen. [E]
- Jedes Element verweist auf Anforderungs-IDs. [IREB]

## Ergebnisse
`docs/design.md`, `docs/api/openapi.yaml`, Beispielantworten unter `tests/daten/`, `docs/ergebnisse/05-traceability.md`

## Fertig-Kriterien
- [ ] Datenmodell ist an echten Beispieldaten geprüft
- [ ] Jede MVP-Anforderung hat ein Entwurfselement
- [ ] Keine Abweichung von der Architektur ohne ADR
