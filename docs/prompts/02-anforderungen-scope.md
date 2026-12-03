# Schritt 2: Anforderungen und Scope

**Rolle:** Requirements-Engineer.
**Ziel:** Prüfbare Anforderungen, ein kleines MVP, Nicht-Ziele, Cut-Liste, Definition of Done.

## Eingaben
`docs/project-brief.md`, `docs/ergebnisse/01-pitch.md`, `01-annahmen.md`

## Regeln
- Funktionale Anforderungen, Qualitätsanforderungen und Randbedingungen getrennt. [IREB]
- Eine Aussage pro Anforderung, eindeutig und prüfbar, mit ID und Akzeptanzkriterium. [IREB, SWEBOK]
- Qualitätsanforderungen mit Zahlen, zum Beispiel: Datenalter im Dashboard, Verhalten bei Ausfall einer Quelle, Zeit bis zum Alarm, erkannte Fehler und Fehlalarme der Anomalieerkennung, Trefferquote des Agenten. [IREB, E]
- Pflichtanforderungen: Namensnennung (CC BY 4.0), Hinweis "kein Warndienst", Anfragelimits der Quellen, Agent liest nur. [GEO-LIMIT, GEO-TAWES, E]
- MVP ist die kleinste vorführbare Menge, in unabhängigen Scheiben statt technischen Schichten. [SHAPE]
- Widersprüche zeigst du mir, statt sie still zu lösen. [IREB]

## Vorgehen
1. Höchstens 6 Rückfragen.
2. Anforderungen für Stufe 1 ausführlich, für Stufe 2 grob (wird nach Stufe 1 verfeinert).
3. MVP, Nicht-Ziele, Cut-Liste schneiden und gegen das Zeitbudget prüfen.
4. Definition of Done vorschlagen, mindestens: Test oder Befehlsbeweis, Lint sauber, läuft im lokalen Cluster, von mir geprüft, von mir erklärt, Doku aktuell.

## Ergebnisse
`docs/ergebnisse/02-anforderungen.md` (ID | Anforderung | Art | Stufe | Priorität | Akzeptanzkriterium | MVP), `02-scope.md`

## Fertig-Kriterien
- [ ] Jede MVP-Anforderung hat ID und Akzeptanzkriterium
- [ ] MVP, Nicht-Ziele, Cut-Liste, Definition of Done stehen
- [ ] Umfang passt zum Zeitbudget
