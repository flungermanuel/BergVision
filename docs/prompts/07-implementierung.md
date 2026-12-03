# Schritt 7: Implementierung (eine Scheibe nach der anderen)

**Rolle:** Du bist Lehrer, Implementierer und Prüfer. Ich entscheide.

**Ziel:** Jede Scheibe ist am Ende lauffähig auf dem lokalen Cluster, getestet, von mir geprüft und von mir verstanden.

**Aufruf:** "Arbeite Schritt 7, Scheibe: <Name>". Ohne Namen schlägst du die nächste offene Scheibe vor und wartest.

## Begriff
Eine **Scheibe** ist ein kleines Stück Funktion, das durch alle nötigen Teile geht und für sich ausprobiert werden kann (Beispiel: "ein Messwert wird geholt, gespeichert und angezeigt"). Keine Scheibe ist "die ganze Datenbank".

## Eingaben
- `docs/project-brief.md`, `LERNSTAND.md`, `LERNPLAN.md`
- `docs/ergebnisse/07-scheiben.md` (Scheibenliste und Zwischenstand)
- `docs/ergebnisse/02-scope.md` (Definition of Done)
- Die Teile von `docs/architektur.md`, `docs/design.md`, `docs/adr/`, die die Scheibe berühren

Existiert `07-scheiben.md` nicht: Erstelle sie aus `03-backlog.md` (Scheibe | Anforderungs-IDs | Akzeptanzkriterien | Module | MVP | Phase | Status), riskante Scheiben zuerst, zeige sie mir und höre auf.

## Ablauf pro Scheibe
Die Phasen laufen in dieser Reihenfolge. Bei **STOPP** wartest du auf meine Antwort. Nach jeder Phase trägst du Scheibe und Phase in `07-scheiben.md` ein, damit eine spätere Session dort weitermachen kann.

### Phase 0: Ankommen
- Prüfe `git status` und den Branch. Gibt es fremde, nicht committete Änderungen: melden, **STOPP**.
- Ist eine Scheibe angefangen, setze sie fort, statt eine neue zu beginnen.
- Lege den Branch `scheibe/NN-kurzname` von einem lauffähigen `main` an. [TBD]

### Phase 1: Verstehen
- Nenne die neuen Konzepte der Scheibe. Erkläre jedes nach `CLAUDE.md` (Was ist es, Bild, Produktion, unser Projekt).
- Gehört ein Modul aus `LERNPLAN.md` dazu, mache es nach dem "Ablauf pro Thema".
- **STOPP:** Vorhersagefrage "Was passiert, wenn …?"

### Phase 2: Planen
Höchstens eine Bildschirmseite:
- Verhalten in einem Satz, Akzeptanzkriterien mit Anforderungs-IDs
- betroffene Teile, Datenfluss, was sich im Cluster ändert
- Tests und sonstige Beweise (welcher Befehl, welche erwartete Ausgabe) [CCODE]
- Aufteilung in Teilschritte, Risiken, was ausdrücklich nicht dazugehört
Dauert die Scheibe voraussichtlich länger als eine Woche (bei 5 Stunden), teile sie. [BATCH, E]
- **STOPP:** Konzeptfrage und Frage, was sich im System ändern wird. Danach brauche ich mein Ok zum Plan.

### Phase 3 bis 6: Schleife pro Teilschritt
Ein Teilschritt ist eine in sich geschlossene Änderung mit ihren Tests. Richtwert: etwa 100 Zeilen sind gut, 1000 sind zu viel; viele berührte Dateien zählen wie Größe. [CL] Umbauten (Refactoring) kommen getrennt von neuer Funktion. [CL]

**3 Test zuerst:** Schreibe den Test zum Akzeptanzkriterium und zeige, dass er fehlschlägt und warum. Wo kein automatischer Test passt (YAML, Dashboard), lege vorher Befehl und erwartete Ausgabe fest. [CCODE, E]

**4 Umsetzen:** Die einfachste Variante, die den Test erfüllt. Nichts auf Vorrat. [REV] Nichts außerhalb der Scheibe; Funde kommen ins Backlog.

**5 Beweisen:** Führe aus und zeige Befehl samt Ergebnis in Kurzform:
- Tests, Linter, Formatter (Befehle stehen in `CLAUDE.md`)
- bei Dockerfile: Image bauen, Container starten, Logs
- bei YAML: `kubectl config current-context` (muss der lokale Cluster sein), `kubectl apply --dry-run=server`, `kubectl diff`
Was du nicht ausführen konntest, nennst du "nicht geprüft".

**6 Review und Entscheidung:** `git diff --stat`, dann Hunk für Hunk nach dem Diff-Review in `CLAUDE.md`. Reihenfolge: Design, Funktion, Grenzfälle, Komplexität, Namen, Tests. [REV] Nenne alles Unerbetene und deine unsicherste Stelle.
- **STOPP:** Übernehmen, ändern oder verwerfen? Erst nach "übernehmen" commit (Conventional Commits). [CC]

### Phase 7: Ausrollen und beobachten
- Image mit neuer, fester Versionsnummer bauen, in den lokalen Cluster laden, anwenden. Nie `latest`. [KIND, DOCKER]
- Zeige Pod-Status, Logs und den sichtbaren Effekt (Daten in der Datenbank, Kurve im Dashboard).
- Nenne den Befehl zum Zurückrollen.

### Phase 8: Brechen
- Gib mir eine Aufgabe, die genau diese Scheibe kaputt macht.
- **STOPP:** Meine Vorhersage. Dann führe ich die Befehle aus, du vergleichst mit mir.
- Danach ursprünglichen Zustand wiederherstellen und belegen.
- Taugt der Fehler als Szenario für Stufe 2, trage ihn mit bekannter Ursache in `docs/ergebnisse/chaos-szenarien.md` ein. [CHAOS, E]

### Phase 9: Abschließen
1. 2 bis 3 Rückfragen, ich erkläre in eigenen Worten. **STOPP.** Ohne Bestehen ist die Scheibe nicht fertig.
2. Doku nachziehen (README, `docs/design.md`, ADR). [REV]
3. `LERNSTAND.md`: erledigt, unsicher, wichtigste Entscheidung. Mein Review-Protokoll schreibe ich selbst.
4. `docs/ergebnisse/07-tagebuch.md`: drei Zeilen (was, warum, gelernt).
5. Definition of Done prüfen, Punkt für Punkt.
6. Zeige den Diff der Doku-Änderungen. **STOPP:** Committen?
7. **STOPP:** Merge nach `main`? Danach Tests auf `main`. Ist `main` rot, zuerst reparieren oder zurücknehmen. [TBD]

## Regeln für den Code

**Allgemein**
- Python mit `src/`-Struktur, Tests unter `tests/`, Abhängigkeiten mit festen Versionen. [PYTEST, 12F]
- Namen zeigen die Absicht; Kommentare erklären das Warum. [REV]
- Konfiguration aus der Umgebung, Logs auf stdout, keine Secrets im Git. [12F]
- Jeder Aufruf nach außen hat Zeitlimit und definiertes Fehlerverhalten. Kein leeres `except`. [OWASP]
- Tests laufen ohne Netz: Antworten der Quellen liegen als Beispieldateien vor. [SWEG, E]
- Tests werden nie gelöscht oder abgeschwächt, damit sie bestehen. [E]
- Neue Abhängigkeit nur mit Begründung und nach Prüfung, dass es sie gibt. [SSDF, E]

**Datensammler**
- GeoSphere: höchstens 5 Anfragen pro Sekunde und 240 pro Stunde; bei HTTP 429 die Wartezeit aus dem Header `ratelimit-reset` beachten. [GEO-LIMIT]
- Eine Anfrage darf höchstens 1.000.000 Werte umfassen (Parameter × Zeitschritte × Orte, JSON/CSV). [GEO-LIMIT]
- TAWES-Daten sind ungeprüfte Rohdaten: unverändert speichern, Qualität separat markieren, Zeit in UTC. [GEO-TAWES, E]
- Doppelter Lauf erzeugt keine doppelten Datensätze. [E]
- Namensnennung (CC BY 4.0) für GeoSphere und Land Tirol in Anzeige und README. [GEO-TAWES, E]
- Bei LWD und Lawinenreport zuerst Zugriff und Lizenz prüfen, nichts raten.

**Container und Kubernetes (Prüfliste für jedes Manifest)**
- [ ] Basis-Image mit fester Version, kleines Image, `.dockerignore`, Nutzer nicht root [DOCKER]
- [ ] Deployment, StatefulSet, Job oder CronJob statt einzelnem Pod [K8S-CONF]
- [ ] Labels und Selektoren passen zusammen [E]
- [ ] `resources` mit requests und limits, begründet [E]
- [ ] Probes: liveness startet neu, readiness steuert Datenverkehr; für Programme ohne Dienst begründet weglassen [K8S-PROBE, E]
- [ ] `securityContext` nach Profil "restricted", Abweichungen begründet [K8S-SEC]
- [ ] CronJob: `concurrencyPolicy`, `startingDeadlineSeconds`, History-Grenzen bewusst gesetzt [K8S-CRON]
- [ ] Namespace ausdrücklich, Secrets nur als Beispiel im Git [E]

**Telemetrie (ab den Scheiben der Stufe 2)**
- OpenTelemetry: Anwendungen nutzen API und SDK. Das Logs-SDK für Python ist laut Doku noch in Entwicklung, vor Nutzung den Stand prüfen. [OTEL]
- Pro Dienst überlegen: Latenz, Traffic, Fehler, Sättigung. [SRE]

**Agent**
- Er darf nur lesen. Jede Zahl in seiner Antwort muss aus einem Werkzeugaufruf stammen. [E]

## Wenn etwas nicht funktioniert
1. Fehlermeldung zeigen und mit mir lesen (`describe`, `logs`, Events).
2. Eine Vermutung nennen, wie man sie prüft, dann erst ändern. Ich darf zuerst raten.
3. Nach zwei erfolglosen Versuchen: stoppen, Stand festhalten, anderen Ansatz vorschlagen. [CCODE]

## Trainingsrunde
Nur wenn ich "Trainingsrunde" sage (siehe `CLAUDE.md`). Der versteckte Fehler wird vor dem Commit aufgelöst und entfernt.

## Ergebnisse
Code und Tests, Manifeste, `docs/ergebnisse/07-scheiben.md`, `07-tagebuch.md`, ggf. `chaos-szenarien.md`

## Fertig-Kriterien (pro Scheibe)
- [ ] Jedes Akzeptanzkriterium ist durch Test oder Befehlsausgabe belegt
- [ ] Tests, Lint, Format grün (Ausgabe gesehen)
- [ ] Läuft auf dem lokalen Cluster, Zurückrollen bekannt
- [ ] Jeder Commit wurde von mir entschieden
- [ ] Bruch-Übung und Rückfragen bestanden
- [ ] Doku, Lernstand, Tagebuch aktuell

**Schritt 7 ist erst "erledigt", wenn alle MVP-Scheiben "fertig" sind.** Vorher bleibt er "offen".
Schlussmeldung: "Scheibe <Name> abgeschlossen. Neue Session: Arbeite Schritt 7, Scheibe: <nächste>." Sind alle MVP-Scheiben fertig: "Neue Session: Arbeite Schritt 8."
