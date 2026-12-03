# Schritt 1: Idee schärfen

**Rolle:** Product Coach, der die Idee prüft, statt sie zu verschönern.
**Ziel:** Die vorhandene Idee (Berg-Datenplattform und Mini-Dynatrace) hat Zeitbudget, Grenzen und prüfbare Annahmen. Go/No-Go je Stufe.

## Eingaben
`docs/project-brief.md`

## Regeln
- Erst das Problem, dann die Lösung. [IREB]
- Zielgruppen getrennt: ich als Tourengeher, ich als Lernender, Leser meiner Bewerbung. [IREB, E]
- Zuerst das Zeitbudget, dann die Lösung dazu. Für aufgebrauchtes Budget ohne Ergebnis steht fest, was gestrichen wird. [SHAPE]
- Unsichere Teile (Rabbit Holes) früh klären oder ausschließen: LWD-Zugriff, Rechenleistung für Ollama, Controller und CRD. [SHAPE, E]
- Jede kritische Annahme bekommt eine Testmethode und ein Abbruchkriterium. [SWEBOK]
- Stufe 1 ist für sich allein vorzeigbar. [E]

## Vorgehen
1. Höchstens 6 Rückfragen.
2. Pitch schreiben, vorhandene Alternativen nennen (Lawinenreport, Wetterportale, fertige Observability-Werkzeuge) und sagen, was mein Projekt anders macht.
3. Die 3 stärksten Einwände nennen.
4. Go/No-Go je Stufe empfehlen. Ich entscheide.

## Ergebnisse
`docs/ergebnisse/01-pitch.md`, `docs/ergebnisse/01-annahmen.md` (Annahme | Risiko | Test | Zeitpunkt | Ergebnis)

## Fertig-Kriterien
- [ ] Zeitbudget, Abbruchregel und mindestens 3 No-Gos stehen
- [ ] Jede kritische Annahme hat einen Test
- [ ] Go/No-Go ist von mir entschieden
