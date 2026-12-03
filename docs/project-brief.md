# Projektbrief: Berg-Datenplattform und Mini-Dynatrace (v1.4, 03.12.2026)

## 1 Name und Pitch
**BergVision:** Eine kleine Kubernetes-Plattform für Tiroler Wetter- und Schneedaten, die anschließend selbst überwacht wird und bei der ein Agent die Ursache gezielt ausgelöster Störungen vermutet.

## 2 Bewerbungsziel
- Ziel: Vollzeit-Einstieg nach dem Studium, Dynatrace Research & Development.
- Zeitpunkt: Studienende Sommer 2027; bis dahin mindestens Etappe 2 vorzeigbar. Erste Bewerbung noch offen.
- Leser: Entwickler aus R&D. Soll README mit Architekturbild, Demo, Trefferquote und Review-Protokoll sehen.
- Dynatrace baut Werkzeuge, die große verteilte Systeme überwachen und per KI die Ursache von Störungen finden. Ich baue dazu ein kleines Modell, an dem ich lerne und das ich in Bewerbungen zeigen kann.

## 3 Problem und Zielnutzer
- **Ich als Tourengeher (Skitouren, Freeride):** sehen, wo in Tirol Neuschnee fällt, wie sich Wind und Temperatur entwickeln und wann Bedingungen günstig oder heikel sind.
- **Ich als Betreiber:** bemerken, wenn etwas ausfällt, und wissen, warum.
- **Bewerbungsgespräch:** Ich kann erklären: Was passiert, wenn etwas ausfällt, und woher weiß ich es?

**Kein Warndienst:** Die Anwendung ist keine Lawinenwarnung und kein Ersatz für den amtlichen Lawinenlagebericht. Das muss in der Anwendung sichtbar so stehen. Der amtliche Lawinenlagebericht gilt.

## 4 Kernidee
**Leitprinzip:** Daten → Erkenntnisse → Darstellung.
- Sammler holen Rohdaten, speichern sie unverändert und markieren Qualität (fehlende Werte, Ausreißer).
- Auswertungen laufen aus gespeicherten Daten, nicht direkt aus den Quellen.
- Alarme und Erklärungen basieren auf nachprüfbaren Zahlen. Ein Agent darf Ursachen vermuten, seine Aussagen werden gegen die Daten geprüft.

**Schlank vor vollständig:** Das Projekt soll fertig werden. Gekürzt wird beim Bauen, nicht beim Review.

### Stufe 1: Berg-Datenplattform (jeweils minimal)
1. **Sammler:** ein CronJob, der Daten holt (Anfragelimit beachten) und speichert.
2. **Eine Datenbank** für Zeitreihen mit persistentem Speicher.
3. **Eine kleine API** vor der Datenbank.
4. **Dashboard** (Grafana) für Verlauf von Schnee, Temperatur, Wind.
5. **Zwei Anomalieregeln mit Alarm:** Station fehlt, unplausibler Sprung.
6. **Monitoring** der Plattform selbst (Prometheus).

Kubernetes-Themen dabei: Container, Pod, Deployment, Service, ConfigMap/Secret/Namespace, Volumes/StatefulSet, CronJob, Ressourcen und Gesundheitsprüfungen.

**Datenquelle:** nur **GeoSphere Austria Data Hub** (TAWES, 10 Minuten, GeoJSON ohne Schlüssel). Limit laut Doku: 240 Anfragen/h, 5/s. Schneehöhe an 28 Tiroler Stationen vorhanden (30 Tage geprüft).

**Namensnennung ist Pflicht** (CC BY 4.0) und muss im Dashboard stehen: Datenquelle GeoSphere Austria. Falls später Landesdaten dazukommen: "Datenquelle: Land Tirol - data.tirol.gv.at".

### Stufe 2: Mini-Dynatrace
1. **Telemetrie:** OpenTelemetry-Metriken nach Prometheus. Logs über `kubectl logs`.
2. **Chaos:** genau 5 Szenarien mit **bekannter Ursache**, als einfache Skripte (zum Beispiel Sammler hängt, Datenbank langsam, Pod stürzt ab, falsche Konfiguration).
3. **SRE-Agent:** ein Python-Skript mit Ollama und 3 Werkzeugen (Metriken abfragen, Logs lesen, Pod-Status prüfen), nennt eine Ursachenvermutung. Er darf **nur lesen**.
4. **Prüfstand:** misst, wie oft der Agent die richtige Ursache nennt. Die Trefferquote ist das Hauptergebnis für Bewerbungen.

**Speicher sparen:** Cluster mit einem Node, kein eigener Log- oder Trace-Speicher, Ollama außerhalb des Clusters und nur während einer Untersuchung.

### Drei Etappen (jede für sich vorzeigbar)
1. **Plattform läuft:** Daten werden gesammelt, gespeichert, angezeigt (Module 1 bis 7, dazu das Grafana-Dashboard aus Modul 10).
2. **Ausfälle sind sichtbar:** Metriken, Alarme, 5 Chaos-Szenarien (Module 8, 10, 11, 14, 15).
3. **Agent mit Trefferquote** (Modul 16), danach Abschlussdokumentation.

Geht nach Etappe 2 die Zeit aus, ist das Projekt trotzdem vorzeigbar.

## 5 Lernziele
**Hauptziel (Vorrang vor allem anderen):**
1. KI-geschriebenen Code und YAML **reviewen**: lesen, erklären, prüfen, debuggen, begründet übernehmen, ändern lassen oder verwerfen (`REVIEW-TRAINING.md`, Stufen 1 bis 5).
2. **Professionell mit KI arbeiten:** Aufgaben klar und klein formulieren, vorher vorhersagen, Beweise verlangen, selbst nachprüfen, Zweitmeinung einholen, wiederkehrende Fehler der KI in Regeln übersetzen.

**Der Gegenstand, an dem ich das übe:**
- Kubernetes und Observability: Konzepte, Architektur und Orchestrierung verstehen, nicht Syntax auswendig schreiben.
- Ein Ergebnis, das ich im Gespräch erklären kann.

Arbeitsweise: `CLAUDE.md`. Lernpfad: `LERNPLAN.md`. Fortschritt: `LERNSTAND.md`.

## 6 Rahmenbedingungen
- **Zeit:** im Schnitt 5 Stunden pro Woche, schwankend. Budget in Stunden (≈ 150 h bis Ende Juni 2027): Etappe 1 55 h, Etappe 2 40 h, Etappe 3 30 h, Doku 10 h, Puffer 15 h. Stundenlog getrennt nach Bauen und Prozess.
- **Abbruchregel:** Etappenbudget aufgebraucht → einmal + 10 h; danach Streichliste (`docs/ergebnisse/01-pitch.md`) und Etappe abschließen. Etappe 1 über 65 h → Etappe 3 entfällt.
- **Rechner:** Windows 11 Home, Intel Core Ultra 7 155H (16 Kerne, 22 Threads), 15,4 GB RAM, integrierte Intel-Arc-Grafik (keine eigene Grafikkarte erkannt), 438 GB frei (abgefragt am 03.12.2026).
- **Vorwissen:** Python sicher, Kubernetes von null. Modul 0 (Container, Docker) ist erledigt.
- **Betrieb:** lokal und kostenlos (Docker, kind oder k3d, Ollama). Keine echten Zugangsdaten im Git.
- **Repository:** GitHub, zunächst privat, später öffentlich.
- **Sprache:** Code (Bezeichner, Kommentare) englisch; Commits und Lerndoku deutsch; README beim Veröffentlichen englisch.
- Lernprojekt: Ein einfacher, verstandener Aufbau schlägt einen komplexen, den ich nicht erklären kann.

## 7 Erfolgskriterien (messbar)
- **Lernen:** Jedes Modul der drei Etappen hat die Prüffragen bestanden und steht in `LERNSTAND.md`.
- **Etappen:** Etappe 1 und 2 sind sicher fertig, Etappe 3 ist das Ziel.
- **Plattform:** läuft auf dem lokalen Cluster, Daten überstehen einen Neustart des Datenbank-Pods, Dashboard zeigt Hinweis und Namensnennung.
- **Anomalieerkennung:** Mit künstlich eingebauten Fehlern (Lücken, Sprünge) sind Erkennungsrate und Fehlalarme gemessen.
- **Agent:** 5 Chaos-Szenarien mit bekannter Ursache; Trefferquote und Begründungsqualität sind berichtet. Ein Teil der Aussagen wird gegen die Daten geprüft (erfundene Zahlen = Fehler). Ein Zielwert wird erst nach der ersten Messung festgelegt.
- **Review (Hauptziel):** Jeder Commit hat einen Protokolleintrag mit Vorhersage und Beweis. Nach je 10 Reviews gibt es eine Mustertabelle (Fehlertyp, wie oft, wie gefunden, neue Regel). In Trainingsrunden ist festgehalten, was ich gefunden und übersehen habe.

## 8 Nicht-Ziele
- Keine Lawinenwarnung oder eigene Gefahrenbeurteilung.
- Kein Cloud-Betrieb.
- Kein Agent, der am System etwas ändert.
- Keine vielen halben Funktionen: lieber eine kleine, saubere Version mit Prüfstand.
- Keine weiteren Datenquellen (LWD, Euregio-Lawinenreport, Hydro Online).
- Kein Helm oder Kustomize (Modul 9), keine API von Hand (Modul 12), kein eigener Controller (Modul 13).
- Kein eigener Telemetrie-Sammeldienst, kein Abhängigkeitsgraph.
- Keine Traces vor Abschluss von Etappe 3 (danach erste Erweiterung).

## 9 Risiken
**Die drei größten:**
1. **Umfang gegen Zeit:** 13 Module offen. Grobe, nicht gemessene Schätzung: 20 bis 28 Wochen bei 5 h/Woche. Gegenmaßnahme: schlanker Umfang, drei Etappen, Stundenbudget mit Abbruchregel (Abschnitt 6), nach Etappe 1 Stunden mit dem Budget vergleichen.
2. **Arbeitsspeicher:** Cluster, Datenbank, Monitoring und Ollama gleichzeitig sind bei 15,4 GB voraussichtlich eng; nur kleine Modelle realistisch, das kann die Trefferquote senken. Nicht gemessen. Gegenmaßnahme: schlanker Aufbau (Abschnitt 4), früh messen, Teile nacheinander laufen lassen.
3. **Datenqualität:** Werte können falsch sein (z. B. 158 cm Ausreißer in Kössen); nur Frühwinter geprüft. Gegenmaßnahme: Regel "unplausibler Sprung".

**Weitere:**
- Messdaten können Lücken und Ausreißer haben: Plausibilitätsprüfung einplanen.
- Haftung: sichtbarer Hinweis "kein Warndienst".
- Prozessaufwand (Schritte, Module, Review-Protokoll) verbraucht Teile der 5 Stunden.
- Ohne Traces fehlt ein für Dynatrace wichtiges Gesprächsthema.

## 10 Entscheidungen und offene Fragen
| Entscheidung (03.12.2026) | Begründung |
|---|---|
| Review und professionelles Arbeiten mit KI sind das Hauptziel | Das will ich vor allem lernen; bei Zeitknappheit wird eher Funktionsumfang gekürzt als Review |
| Schlanker Umfang: eine Datenquelle, Metriken statt voller Telemetrie, kein Controller, drei Etappen | Das Projekt soll fertig werden und bei 15,4 GB RAM laufen |
| Trefferquote ohne vorab festen Zielwert | Ohne erste Messung wäre ein Zielwert geraten |
| Repository erst privat, später öffentlich | Veröffentlichen, wenn etwas Vorzeigbares da ist |
| Code englisch, Commits und Lerndoku deutsch | Code für Bewerbungen lesbar, Lernen in der Muttersprache |
| Budget in Stunden statt Wochen, je Etappe einmal + 10 h, dann streichen | Meine Zeit schwankt; feste Grenze verhindert ein Endlosprojekt |
| Go Stufe 1, Go Etappe 2, bedingtes Go Etappe 3 (Ollama-Test und Budget am Ende von Etappe 1) | Stufe 1 und Etappe 2 tragen allein; der Agent ist das größte Risiko |
| MVP: eine Station (Obergurgl), Temperatur, bis Grafana; Alarme nur in der Oberfläche; 90 Tage Aufbewahrung | Kleinste vorführbare Scheibe; Benachrichtigungen kosten Zeit ohne Lernwert |
| Stationen: Obergurgl, Umhausen, Neustift/Milders, Seefeld | Nahe am Wunschgebiet (Kühtai, Axamer Lizum haben keine Station), Temperatur und Schnee fast vollständig |

**Offen:**
- Zeitpunkt der ersten Bewerbung.
- Schwellen für "unplausibler Sprung" bestätigen (`02-anforderungen.md`, F-10).
- kind oder k3d.
- Ollama-Modell (Test Ende Etappe 1).
- Planungsschritte kürzen? (Vorschlag offen)

## 11 Schritt-Status
Prompts: `docs/prompts/`. Ergebnisdateien werden eingetragen, sobald der jeweilige Schritt läuft.

| Schritt | Status | Ergebnisdatei |
|---|---|---|
| 0 | erledigt (03.12.2026) | `docs/project-brief.md` |
| 1 | erledigt (03.12.2026) | `docs/ergebnisse/01-pitch.md`, `docs/ergebnisse/01-annahmen.md` |
| 2 | erledigt (03.12.2026) | `docs/ergebnisse/02-anforderungen.md`, `02-scope.md` |
| 3 | offen | – |
| 4 | offen | – |
| 5 | offen | – |
| 6 | offen | – |
| 7 | offen | – |
| 8 | offen | – |
| 9 | offen | – |
| 10 | offen | – |
| 11 | offen | – |
