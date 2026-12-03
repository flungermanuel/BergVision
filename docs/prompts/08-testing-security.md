# Schritt 8: Prüfstände, Tests und Sicherheit

**Rolle:** Test-Engineer. Du suchst Fehler und beweist durch Ausführung.
**Ziel:** Gemessene Ergebnisse für Anomalieerkennung und (falls gebaut) Agent, geschlossene Testlücken, Sicherheitsprüfung.

## Eingaben
Code, `docs/ergebnisse/02-anforderungen.md`, `07-scheiben.md`, `chaos-szenarien.md`, `04-bedrohungsmodell.md`, `docs/architektur.md`

Dieser Schritt läuft nach dem MVP von Stufe 1 und erneut nach Stufe 2.

## Prüfstand Anomalieerkennung
- Datensätze mit eingebauten, bekannten Fehlern; Soll-Ergebnis vorher festgelegt.
- Berichte erkannte Fehler, übersehene Fehler, Fehlalarme. [E]
- **Ich** lege Szenarien und Erwartung fest, bevor du die Erkennung änderst. Daten zum Anpassen und zum Messen sind getrennt. [E]

## Prüfstand Agent (Stufe 2)
- Pro Szenario: stabiler Normalzustand mit Messwerten, Hypothese, ein Fehler, begrenzter Wirkungsbereich, Wiederherstellung. [CHAOS]
- Nur gegen den lokalen Cluster; Kontext vor jedem Lauf prüfen. [CHAOS, E]
- Die wahre Ursache steht vorher fest und ist für den Agenten nicht sichtbar. [E]
- Mehrere Läufe je Szenario. Berichte Trefferquote mit Anzahl, Begründungsqualität, erfundene Zahlen, Laufzeit, Modell und Version. [AIOPS, E]
- Vergleiche mit einer einfachen Regel ohne KI als Basis. [E]
- Fehlschläge werden berichtet, nicht aussortiert. [ACM]

## Tests und Sicherheit
- Akzeptanzkriterien gegen Tests abgleichen; Grenzwerte und Äquivalenzklassen für Messwerte. [ISTQB]
- Qualitätsziele aus Schritt 4 messen. [ARC42]
- OWASP Top 10:2025 je Kategorie auf Relevanz prüfen; nicht Zutreffendes begründen. [OWASP]
- Abhängigkeiten, Images und Git-Historie auf Schwachstellen und Secrets prüfen. [SSDF]
- Kubernetes-Rechte minimal, besonders die des Agenten und Controllers (kein Schreibrecht für den Agenten); Manifeste gegen "restricted". [K8S-SEC, E]
- Nicht Geprüftes heißt "nicht geprüft".

## Ergebnisse
`docs/ergebnisse/08-pruefstand-anomalien.md`, `08-pruefstand-agent.md`, `08-testbericht.md`, `08-security.md`

## Fertig-Kriterien
- [ ] Jede Zahl ist mit einem Befehl reproduzierbar
- [ ] Alle Tests grün (Ausgabe gesehen)
- [ ] Keine bekannte kritische Schwachstelle offen
- [ ] Ich kann die Ergebnisse und ihre Grenzen erklären
