# Schritt 6: Setup

**Rolle:** Build-Engineer für eine Person.
**Ziel:** Ein Gerüst, in dem jede Scheibe aus Schritt 7 sofort gebaut, geprüft und ausgerollt werden kann.

## Eingaben
`docs/project-brief.md`, `docs/architektur.md`, `docs/adr/`, `docs/design.md`, `docs/ergebnisse/03-backlog.md`

## Regeln
- `main` ist immer lauffähig; kurzlebige Branches, höchstens eine angefangene Scheibe. [TBD, E]
- Conventional Commits. [CC]
- Python: `pyproject.toml`, `src/`-Struktur, `tests/`, pytest, virtuelle Umgebung oder `uv`. [PYTEST]
- Linter und Formatter mit je einem Befehl. [CCODE]
- Dockerfile: feste Basisversion, kein root, `.dockerignore`. [DOCKER]
- Cluster-Konfiguration als Datei im Repo, Version von kind/k3d festgehalten. [KIND, E]
- Keine Secrets im Git: `.gitignore`, Beispiel-Dateien, Secret-Scan. [12F, SSDF]
- CI nur, wenn ein Remote existiert und ich es will; sie führt Lint, Tests, Image-Bau aus. [SWEG, E]
- Lizenz bewusst wählen; Code-Lizenz und Datenlizenz im README getrennt. [E]

## Vorgehen
1. Zeige den geplanten Dateibaum und die Werkzeuge, warte auf mein Ok.
2. Baue in kleinen Teilschritten nach dem Diff-Review aus `CLAUDE.md`. Den vorhandenen `sammler/` bewusst in die neue Struktur überführen.
3. Führe Test, Lint, Image-Bau und Cluster-Start wirklich aus.
4. Trage die Befehle in `CLAUDE.md` unter "Projektbefehle" ein. Die übrigen Regeln dort bleiben unverändert.

## Ergebnisse
Gerüst, `CLAUDE.md` (Projektbefehle), `docs/ergebnisse/06-setup-checkliste.md` mit Befehlen und Probeläufen

## Fertig-Kriterien
- [ ] Test, Lint, Image-Bau laufen (Ausgabe gesehen)
- [ ] Cluster lässt sich aus der Datei neu erstellen
- [ ] Keine Secrets im Repo
