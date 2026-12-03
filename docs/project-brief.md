# Projektbrief: Berg-Datenplattform und Mini-Dynatrace (Entwurf v1.0, 02.12.2026)

## Worum es geht
Ich bin Informatikstudent in Innsbruck und lerne Kubernetes und Observability von null, mit dem Ziel, mich später bei Dynatrace (Research & Development) bewerben zu können. Dynatrace baut Werkzeuge, die große verteilte Systeme überwachen und per KI die Ursache von Störungen finden. Ich baue dazu ein kleines Modell, an dem ich lerne und das ich in Bewerbungen zeigen kann.

Das Projekt hat zwei Stufen, die aufeinander aufbauen:

1. **Berg-Datenplattform (Stufe 1):** Eine Anwendung, die öffentliche Wetter-, Schnee- und Lawinendaten für Tirol sammelt, speichert, anzeigt und auf Auffälligkeiten prüft. Sie läuft auf einem lokalen Kubernetes-Cluster. Hier lerne ich Kubernetes-Grundlagen an einer Anwendung, die mich selbst interessiert (Skitouren, Freeride).
2. **Mini-Dynatrace (Stufe 2):** Die Plattform aus Stufe 1 wird zum Überwachungsobjekt. Ich baue ein System, das sie misst, Auffälligkeiten erkennt und mit einem Agenten die Ursache vermutet. Das ist das Projekt, das ich in Bewerbungen zeige.

## Lernziel (wichtiger als das Produkt)
- Konzepte, Architektur und Orchestrierung verstehen, nicht Syntax auswendig schreiben.
- KI-generierten Code und YAML **lesen, prüfen und bewerten** können (Diff-Review). Das ist eine Kernfähigkeit, siehe `REVIEW-TRAINING.md`.
- Ein Ergebnis, das ich im Gespräch erklären kann: Was passiert, wenn etwas ausfällt, und woher weiß ich es?

Arbeitsweise und Lehrerrolle stehen in `CLAUDE.md`, der Lernpfad in `LERNPLAN.md`, mein Fortschritt in `LERNSTAND.md`.

## Leitprinzip der Architektur
Daten → Erkenntnisse → Darstellung.
- Sammler holen Rohdaten, speichern sie unverändert und markieren Qualität (fehlende Werte, Ausreißer).
- Auswertungen laufen aus gespeicherten Daten, nicht direkt aus den Quellen.
- Alarme und Erklärungen basieren auf nachprüfbaren Zahlen. Ein Agent darf Ursachen vermuten, aber seine Aussagen werden gegen die Daten geprüft.

## Stufe 1: Berg-Datenplattform

### Nutzen
Für mich: sehen, wo in Tirol Neuschnee fällt, wie sich Wind und Temperatur entwickeln, und wann Bedingungen für Touren günstig oder heikel sind. Keine Lawinenwarnung und kein Ersatz für den amtlichen Lawinenlagebericht. Das muss in der Anwendung sichtbar so stehen.

### Datenquellen (Stand der Recherche)
- **GeoSphere Austria Data Hub:** Wetterstationen, 10-Minuten-Auflösung, Zugriff per Schnittstelle als GeoJSON, ohne Schlüssel. Es gibt ein Anfragelimit pro Abruf (Dokumentation prüfen).
- **Lawinenwarndienst Tirol (LWD):** etwa 200 Wettermessstationen, Rohdaten unter CC BY 4.0, Zugriff zum Beispiel über das Python-Paket `lwdmeteo`. Rohdaten enthalten Lücken und Ausreißer.
- **Euregio-Lawinenreport (optional, später):** täglich zur Saison, Datenformat CAAML v6. Ob es eine offene Abruf-Schnittstelle gibt, ist **nicht geprüft**.
- **Hydro Online Tirol (optional):** Schneehöhen und Niederschlag, ebenfalls Landesdaten.
- **Lizenz:** Namensnennung ist Pflicht, z. B. "Datenquelle: Land Tirol - data.tirol.gv.at" bzw. GeoSphere Austria. Muss im Dashboard stehen.

### Komponenten
1. **Sammler:** CronJobs, die Daten holen (Anfragelimit beachten) und speichern.
2. **Zeitreihen-Datenbank** mit persistentem Speicher.
3. **API** vor der Datenbank.
4. **Dashboard** (Grafana) für Karte/Verlauf von Schnee, Temperatur, Wind.
5. **Anomalieerkennung und Alarme:** ausgefallene Stationen, unplausible Sprünge, Neuschnee-Schwellen.
6. **Monitoring** der Plattform selbst (Prometheus).

### Kubernetes-Themen, die dabei dran sind
Container, Pod, Deployment, Service, ConfigMap/Secret/Namespace, Volumes/StatefulSet, CronJob, Ressourcen und Gesundheitsprüfungen, Helm oder Kustomize. Reihenfolge laut `LERNPLAN.md`, Teil A und B.

## Stufe 2: Mini-Dynatrace

1. **Telemetrie:** Alle Dienste senden Metriken, Logs und Traces mit OpenTelemetry.
2. **Sammeldienst:** Speichert Telemetrie und zeigt, welcher Dienst von welchem abhängt.
3. **Kubernetes-API und Controller:** Eigenes Wissen über die API (REST, watch). Ein einfacher Controller, der Sammler pro Datenquelle verwaltet, evtl. eigener Ressourcentyp.
4. **Chaos-Szenarien:** Absichtlich Fehler auslösen (Sammler hängt, Datenbank langsam, Pod stürzt ab, falsche Konfiguration). Jedes Szenario hat eine **bekannte Ursache**.
5. **Erkennung und SRE-Agent:** Ein Agent (lokal mit Ollama) bekommt Werkzeuge (Metriken abfragen, Logs lesen, Pod-Status prüfen) und nennt eine Ursachenvermutung. Er darf zunächst **nur lesen**, nichts ändern.
6. **Prüfstand:** Wie oft nennt der Agent in den Chaos-Szenarien die richtige Ursache? Die Trefferquote ist das Hauptergebnis für Bewerbungen.

## Prüfstände (Evals)
- **Anomalieerkennung:** künstlich eingebaute Fehler in Daten (Lücken, Sprünge), gemessen: wie viele werden erkannt, wie viele Fehlalarme?
- **Agent:** Liste von Chaos-Szenarien mit bekannter Ursache, Trefferquote und Begründungsqualität. Ein Teil der Aussagen des Agenten wird gegen die Daten geprüft (erfundene Zahlen = Fehler).
- **Review:** Muster aus meinen Diff-Reviews (welche Fehler die KI wiederholt macht), siehe `REVIEW-TRAINING.md`.

## Rahmenbedingungen
- Lokale Entwicklung, kostenlos: Cluster mit kind oder k3d, Docker. Betriebssystem und Zeit pro Woche: **noch offen**, bitte in der ersten Session erfragen und in `LERNSTAND.md` festhalten.
- Kein Cloud-Betrieb nötig, keine echten Zugangsdaten im Git.
- Ollama läuft lokal. Die Leistung hängt von meinem Rechner ab (noch offen).
- Es handelt sich um ein Lernprojekt: Ein einfacher, verstandener Aufbau schlägt einen komplexen, den ich nicht erklären kann.

## Roadmap (grob, ohne Zeitplan)
1. Teil A des Lernplans: Docker, Cluster, Pod, Deployment, Service, Konfiguration.
2. Teil B: Sammler, Datenbank, API, Dashboard, Alarme.
3. Teil C: Telemetrie, API und Controller, Chaos-Szenarien, SRE-Agent, Prüfstand.
4. Abschluss: Architekturdiagramm, Entscheidungen, Ergebnisse für Bewerbungen.

Nach Teil A entscheide ich, wie weit ich gehe.

## Offene Fragen und Risiken
- **Datenzugang:** Anfragelimits und Aktualisierungsintervalle der Quellen prüfen, bevor die Sammler gebaut werden. Ob der Lawinenreport offen abrufbar ist, ist offen.
- **Datenqualität:** LWD-Daten sind Rohdaten. Plausibilitätsprüfung einplanen.
- **Haftung und Hinweis:** Die Anwendung ist kein Warndienst. Der amtliche Lawinenlagebericht gilt.
- **Rechenleistung:** Reicht mein Rechner für Cluster, Datenbank, Monitoring und Ollama gleichzeitig? Im Zweifel Teile nacheinander laufen lassen.
- **Umfang:** Stufe 2 ist groß. Lieber eine kleine, saubere Version mit Prüfstand als viele halbe Funktionen.

## Arbeitsregeln
- Erst das Konzept erklären, dann bauen (siehe `CLAUDE.md`).
- Ein Branch und ein Review pro Schritt, kein Commit ohne meine Entscheidung (siehe `REVIEW-TRAINING.md`).
- Architekturentscheidungen als kurze Begründung in `LERNSTAND.md` festhalten.
- Behaupte nichts als funktionierend, was nicht ausgeführt und belegt wurde.

## Schritt-Status
- Noch kein Schritt begonnen. Die Schritt-Prompts in `docs/prompts/` fehlen noch.
