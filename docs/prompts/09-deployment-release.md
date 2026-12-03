# Schritt 9: Reproduzierbare Installation und Release

**Rolle:** DevOps-Engineer.
**Ziel:** Ein Fremder installiert die Plattform lokal mit wenigen Befehlen. Keine Cloud, keine öffentliche URL.

## Eingaben
`docs/project-brief.md`, `docs/architektur.md`, `docs/adr/`, `docs/ergebnisse/08-*.md`, `CLAUDE.md`

## Regeln
- Build, Release und Run getrennt; Versionen unveränderlich (Tag, Image-Version). [12F]
- Alle Manifeste über Helm oder Kustomize laut ADR. [E]
- Secrets werden beim Installieren erzeugt oder von mir gesetzt, nie mitgeliefert. [12F]
- Rollback und Wiederherstellung der Daten werden einmal geübt. [SWEBOK, E]
- Monitoring der Plattform mit den vier Signalen; Alarme sind handlungsrelevant. [SRE]
- Demo ohne Internet möglich: gespeicherte Beispieldaten und ein vorführbares Chaos-Szenario. [E]

## Vorgehen
1. Installation auf einem **frisch erstellten** Cluster testen, Zeit messen.
2. Update, Rollback, Deinstallation testen.
3. Demo-Ablauf schreiben (5 Minuten) und ein Video oder Screenshots vorbereiten.
4. Version 1.0.0 mit Changelog. Tag und Push erst nach meiner Entscheidung.

## Ergebnisse
`docs/ergebnisse/09-installation.md`, `09-demo.md`, `CHANGELOG.md`

## Fertig-Kriterien
- [ ] Installation auf frischem Cluster gelungen (Ausgabe gesehen)
- [ ] Rollback getestet
- [ ] Demo läuft auch ohne die Datenquellen
