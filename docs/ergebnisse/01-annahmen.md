# Schritt 1: Kritische Annahmen (03.12.2026)

Jede Annahme hat einen Test und ein Abbruchkriterium. "Ergebnis" wird eingetragen, sobald der Test gelaufen ist.

| Annahme | Risiko | Test | Zeitpunkt | Abbruchkriterium | Ergebnis |
|---|---|---|---|---|---|
| GeoSphere (TAWES) liefert Schneehöhe für genug Tiroler Stationen | mittel | Stationsliste und Parameter per API abfragen, Tiroler Stationen mit Schneehöhe zählen | vor Modul 7 | weniger als 3 Stationen → Schnee streichen, nur Temperatur und Wind | **bestanden** (03.12.2026, 30 Tage, 51 Stationen): 28 Tiroler Stationen mit ≥ 99 % Schneehöhe; gewählt 4 Stationen, siehe `02-anforderungen.md`. Nur Frühwinter geprüft. |
| Das Anfragelimit erlaubt einen Abruf alle 10 Minuten | niedrig | Doku GEO-LIMIT lesen, Anfragen pro Stunde ausrechnen | vor Modul 7 | reicht nicht → Intervall 30 oder 60 Minuten | offen |
| 15,4 GB RAM reichen für Cluster, Datenbank und Monitoring gleichzeitig | mittel | Speicherverbrauch mit `docker stats` messen, wenn alles läuft | Anfang Etappe 2 | mehr als 12 GB → Teile nacheinander laufen lassen | offen |
| Ein kleines Ollama-Modell nennt auf diesem Rechner brauchbare Ursachen | hoch | 1-h-Test: ein handgebautes Szenario (Logs + Pod-Status als Text), 5 Läufe | Ende Etappe 1 | weniger als 3 von 5 richtig oder mehr als 2 Minuten pro Antwort → Etappe 3 entfällt | offen |
| Das Zeitbudget reicht (≈ 150 h bis Sommer 2027) | hoch | Stundenlog führen, nach Etappe 1 mit 55 h vergleichen | Ende Etappe 1 | mehr als 65 h → Etappe 3 entfällt | offen |
| Der Prozess (Schritte, Review-Protokoll) frisst nicht zu viel Zeit | mittel | Prozessstunden im Log getrennt erfassen | Ende Etappe 1 | mehr als 25 % der Stunden → Planungsschritte zusammenlegen | offen |
| LWD-Zugriff | – | – | – | ausgeschlossen (Brief, Abschnitt 8) | ausgeschlossen |
| Controller und CRD | – | – | – | ausgeschlossen (Brief, Abschnitt 8) | ausgeschlossen |
