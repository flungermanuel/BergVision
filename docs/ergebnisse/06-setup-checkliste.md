# Schritt 6: Setup-Checkliste (11.12.2026)

## Was steht hier und wozu?
Beweise, dass das Gerüst funktioniert. Die Befehle selbst stehen in `CLAUDE.md` unter "Projektbefehle".

## Probeläufe
| Prüfung | Ergebnis | Wann, wo |
|---|---|---|
| `uv sync --locked` | exit 0, 8 Pakete, Python 3.12.16 | 11.12., Laptop |
| `uv run pytest` | 2 passed | 11.12., Laptop und CI |
| `uv run ruff check .` / `ruff format --check .` | All checks passed / 3 files already formatted | 11.12., Laptop und CI |
| `docker build` | gebaut, 177 MB | 10.12., Laptop; 11.12. auch CI |
| `docker run` | eine Logzeile, exit 0; Nutzer `uid=10001`; Schreiben nach `/etc` und in den eigenen Code: Permission denied | 10.12., Laptop |
| `kind create cluster --config …` | Node `Ready`, v1.37.0; zweimal erstellt und gelöscht (2 min 48 s mit Download, danach 40 s) | 10.12., Laptop |
| gitleaks über die Geschichte | 21 commits scanned, no leaks found | 11.12., CI (Log selbst angesehen) |
| gitleaks-Gegenprobe | erfundener Schlüssel im Ordner wird gefunden (`gitleaks dir`); `gitleaks git` sieht Uncommittetes nicht | 11.12., Laptop |
| CI (GitHub Actions) | grün, 16 s, Commit `da8c62e` | 11.12. |

## Fertig-Kriterien
- [x] Test, Lint, Image-Bau laufen (Ausgabe gesehen)
- [x] Cluster lässt sich aus der Datei neu erstellen
- [x] Keine Secrets im Repo (soweit gitleaks sie erkennt)

## Gefunden und behoben
- `.gitignore` deckte `db.env` oder `probe.env` nicht ab; ergänzt um `*.env`. Der Schutz war behauptet, aber nicht ausprobiert.
- Nach dem Verschieben des Ordners zeigte `.venv` auf den alten Ort; Tests hätten alten Code geprüft. Neu erzeugt.
- ruff hätte auch Markdown-Dateien formatiert; auf `src/` und `tests/` beschränkt.

## Merken für die Scheiben
- **1a/1b:** Ein lokales Image ist im Cluster nicht sichtbar, erst `kind load docker-image …`.
- **1a:** kind bringt eine StorageClass mit (`standard`, local-path); der offene Punkt aus ADR 0001 ist geklärt.
- **1d:** Sobald der Sammler Pakete braucht, muss das Dockerfile sie installieren (heute reicht `PYTHONPATH`).
- **1f (Risiko T1):** Docker darf nur 7,44 GiB nutzen; der leere Node brauchte rund 533 MiB. Q-09 rechnet mit 12 GB.

## Nicht geprüft
- Start des Images im Cluster.
- Der Befehl `kind load docker-image`.
