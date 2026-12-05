# Schritt 3: Risiken (05.12.2026)

## Was steht hier und wozu?
- **Risiko:** etwas, das passieren *kann* und den Plan stört.
- **Auslöser:** ein messbares Zeichen, dass das Risiko eintritt. Ich prüfe die Auslöser jeden Sonntag in der Rückschau.
- **Gegenmaßnahme:** was ich dann tue (oder schon vorher tue, damit es nicht eintritt).
- **T** = technisch, **O** = Organisation und Zeit.

Wahrscheinlichkeit und Auswirkung sind grob geschätzt (hoch / mittel / niedrig), nicht gemessen.

| ID | Risiko | Wahrsch. | Auswirkung | Auslöser | Gegenmaßnahme | Wann prüfen |
|---|---|---|---|---|---|---|
| T1 | **Arbeitsspeicher reicht nicht:** Cluster, Datenbank, Grafana und Prometheus zusammen machen den Rechner (15,4 GB) langsam. | mittel | hoch | `docker stats` zeigt mehr als 10 GB, oder der Rechner lagert spürbar aus. | Früh messen (1f, 6b); kleine Images; Grenzen pro Pod (6a); Teile nacheinander statt gleichzeitig laufen lassen. | 1f, 6b, Rückschau |
| T2 | **Datenquelle ändert sich oder liefert Lücken:** GeoSphere ändert das Antwortformat, ist nicht erreichbar oder eine Station liefert wochenlang nichts (Obergurgl hatte 81 % Schneehöhe). | mittel | mittel | Sammler schreibt einen Tag lang keinen Wert, oder das Log zeigt einen Fehler beim Lesen der Antwort. | Eine echte Antwort als Testdatei speichern und dagegen testen (1b); Lücken als "fehlend" speichern (F-03); Station tauschen, Liste aus `02-anforderungen.md`. | 1b, 1g, Rückschau |
| T3 | **Ollama-Modell zu schwach oder zu langsam:** Ohne eigene Grafikkarte antwortet ein kleines Modell zu langsam (Q-08: 2 min) oder rät nur. | hoch | hoch (für Etappe 3) | Ollama-Test (W17): eine Antwort dauert mehr als 2 min, oder das Modell kann eine einfache Logzeile nicht deuten. | Test früh und billig (2 h) bei M2; kleineres Modell probieren; sonst Etappe 3 streichen. Etappe 2 ist für sich vorzeigbar. | M2 |
| T4 | **Windows-Werkzeuge haken:** Docker Desktop, WSL2 oder Port-Forward von kind/k3d machen unter Windows Probleme. | mittel | mittel | Scheibe 1a dauert mehr als 6 h, oder Port-Forward zu Grafana klappt in 1c nicht. | Zeitbox: nach 6 h ohne Erfolg das andere Werkzeug (k3d statt kind oder umgekehrt) probieren; Fehler und Lösung im Lernstand notieren. | 1a, 1c |
| T5 | **Datenbank passt nicht:** Die gewählte Zeitreihen-Datenbank ist schwer anzubinden (Sammler, Grafana) oder zu groß. | niedrig | mittel | In 1d oder 1h braucht das Anbinden mehr als eine Woche. | Datenbank bewusst einfach wählen (Entscheidung in Schritt 4 bis 6); Grafana-Anbindung schon in 1d einmal kurz ausprobieren. | 1d, 1h |
| O1 | **Abschlussarbeit frisst Zeit:** Die Arbeit am Studium braucht mehr Stunden als gedacht, besonders gegen Ende. | hoch | hoch | Zwei Wochen in Folge weniger als 3 h im Stundenlog. | Puffer (27 h) nutzen; danach Cut-Liste aus `02-scope.md`; nie das Review kürzen, lieber Funktionen. Abgabetermin der Arbeit in die Roadmap eintragen, sobald er feststeht. | Rückschau |
| O2 | **Wiedereinstieg nach Pausen:** Nach Silvester (W4) und den Prüfungen (W7 bis W9) ist Wissen weg. | hoch | mittel | Der erste Block nach der Pause ist nur Wiederholung, ohne Fortschritt. | Vor jeder Pause Notiz "wo stehe ich, was kommt" in `LERNSTAND.md`; ersten Block danach bewusst als Wiederholung einplanen (30 min). | W5, W10 |
| O3 | **Prozess frisst Bauzeit:** Planung, Review-Protokoll und Doku brauchen zu viel von den 5 h. | mittel | mittel | Monatsrückschau: mehr als 40 % der Stunden sind "Prozess". | Planungsschritte gekürzt (4 bis 6 in einer Woche); Protokolleinträge kurz halten; Review selbst nicht kürzen (Hauptziel). | Monatlich |
| O4 | **Ein Modul bleibt hängen:** Ich bestehe die Prüffragen nicht und komme nicht weiter. | mittel | mittel | Ein Modul braucht mehr als 2 Wochen. | Anders erklären lassen (neues Bild), Modul kleiner schneiden, Bruch-Übung wiederholen; Puffer-Woche nutzen. | Rückschau |
| O5 | **Etappe 3 passt nicht in den Zeitraum:** Schon ohne Agent sind 102 von 129 h verplant. | hoch | mittel | M2 später als 18.04.2027, oder Etappe 1 über 65 h. | Abbruchregel aus dem Brief; Etappe 3 erst nach Juni oder streichen; Entscheidung bei M2 im Brief festhalten. | A, M2 |

Drei größte für die nächsten Wochen: **T4** (gleich in 1a), **T2** (in 1b), **O2** (Pausen im Jänner und Februar).
