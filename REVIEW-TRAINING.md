# Training: KI-generierten Code lesen, kontrollieren, bewerten

Ziel: Bei jeder Änderung schnell sehen, was sich wirklich ändert, beurteilen, ob es richtig und sicher ist, und daraus lernen, wie sich die KI verhält.

## Das Grundprinzip

Ein Review ist ein Vergleich zwischen **dem, was du erwartest**, und **dem, was passiert ist**. Die Abweichung ist das Signal. Deshalb schreibst du immer erst die Vorhersage, dann liest du den Diff.

## Wie man einen Diff liest

Befehle:
- `git diff --stat`: welche Dateien, wie viele Zeilen. Erst der Überblick.
- `git diff`: alles. `git diff Datei`: eine Datei.
- `git add -p`: Hunk für Hunk durchgehen und einzeln annehmen oder ablehnen. Das ist das beste Werkzeug zum Üben.
- `kubectl diff -f datei.yaml`: zeigt, was sich im Cluster ändern würde.
- `kubectl apply --dry-run=server -f datei.yaml`: lässt den Cluster die Datei prüfen, ohne etwas zu ändern.

Aufbau eines Diffs:
- Zeilen mit `-` wurden entfernt, Zeilen mit `+` kamen hinzu, Zeilen ohne Zeichen sind Kontext.
- `@@ -12,6 +12,9 @@` ist der Beginn eines Hunks (Zeilen 12 bis 17 vorher, 12 bis 20 nachher).
- Eine geänderte Zeile erscheint als `-` alt, direkt darunter `+` neu. Vergleiche die beiden bewusst.

## Die fünf Fragen an jeden Diff

1. **Absicht:** Was soll die Änderung bewirken, in einem Satz?
2. **Umfang:** Passt die Größe zur Aufgabe? Wurden Dateien angefasst, die nichts damit zu tun haben?
3. **Fehlendes:** Was steht nicht drin, aber sollte? (Tests, Fehlerbehandlung, Grenzfälle, Doku)
4. **Risiko:** Was kann dadurch kaputtgehen, wer verwendet diese Stelle noch?
5. **Beweis:** Woher weiß ich, dass es funktioniert? Wurde es ausgeführt, gibt es einen Test, den ich selbst laufen lassen kann?

Danach eine von drei Entscheidungen: **übernehmen**, **ändern lassen** (mit konkreter Rückmeldung) oder **verwerfen**. Immer mit einem Satz Begründung.

## Warnzeichen bei KI-generiertem Code

Allgemein:
- Tests wurden gelöscht, abgeschwächt oder so angepasst, dass sie bestehen, statt den Fehler zu beheben.
- Fehler werden verschluckt (`except: pass`, leere Fehlerbehandlung, überall Standardwerte).
- Fest eingebaute Werte, Passwörter oder Schlüssel im Code.
- Funktionen oder Bibliotheken, die es nicht gibt (erfundene Namen). Prüfe unbekannte Namen in der Dokumentation.
- Neue Abhängigkeiten, die nicht nötig sind.
- Änderungen an Dateien, die nicht zur Aufgabe gehören.
- Der Code sieht richtig aus, aber es gibt keinen Nachweis, dass er läuft.
- Große Umbauten statt kleiner Schritte.

Bei Kubernetes-YAML:
- Image mit `latest` oder ohne feste Version.
- Keine `resources` (requests und limits) oder keine Gesundheitsprüfungen (probes).
- Labels und Selektoren passen nicht zusammen (Service findet keine Pods).
- Secrets im Klartext im YAML oder im Git.
- `privileged: true`, Ausführung als root ohne Grund.
- Falscher Namespace, falsche Ports, falsche Dienstnamen.
- `restartPolicy` oder Job-Wiederholungen, die bei einem Fehler endlos weiterlaufen.

## Ablauf für jede Änderung

1. Branch anlegen, Aufgabe formulieren.
2. **Vorhersage** aufschreiben: Welche Dateien, ungefähr wie viele Zeilen, welches Verhalten?
3. Claude ändert den Code.
4. `git diff --stat` ansehen: Stimmt der Umfang mit der Vorhersage überein?
5. Mit `git add -p` jeden Hunk lesen, die fünf Fragen beantworten und erklären lassen, was unklar ist.
6. Selbst ausführen oder testen. Nicht dem Bericht allein glauben.
7. Entscheidung und kurzes Protokoll in `LERNSTAND.md`:
   `Absicht | Umfang | Auffälliges | Beweis | Entscheidung (+Grund)`
8. Erst dann committen.

## Stufen

- **Stufe 1: Lesen.** YAML und Python Zeile für Zeile erklären können. (Teil A des Lernplans)
- **Stufe 2: Diffs verstehen.** Struktur lesen, Vorhersage mit Ergebnis vergleichen.
- **Stufe 3: Risiken erkennen.** Warnzeichen finden, Grenzfälle benennen.
- **Stufe 4: Evaluieren.** Tests und Prüfstände selbst entwerfen, damit der Beweis nicht von der KI kommt.
- **Stufe 5: Muster ziehen.** Nach 10 Reviews auswerten: Welche Fehler macht die KI wiederholt? Daraus neue Regeln für `CLAUDE.md`.

Du bist fertig mit einer Stufe, wenn du die Übungen ohne Hilfe schaffst.

## Übungen

1. **Vorhersage-Übung (ab sofort, jeder Schritt):** Immer erst erwarten, dann lesen. Notiere, wie oft du richtig lagst.
2. **Erklär-zurück:** Nimm einen Hunk und erkläre in eigenen Worten, was er bewirkt und was passieren würde, wenn man ihn entfernt.
3. **Absichtlich kaputt machen:** Du änderst selbst eine Zeile im YAML falsch (z. B. Label, Port, Image-Name) und sagst vorher, welche Fehlermeldung kommt. Danach lässt du Claude den Fehler finden und vergleichst, ob es dieselbe Ursache nennt.
4. **Trainingsrunde (ab Stufe 3):** Du sagst "Trainingsrunde". Claude baut einen versteckten, realistischen Fehler in eine Änderung ein. Du schreibst deinen Review, dann löst Claude auf. Notiere, was du gefunden und übersehen hast.
5. **Zweitmeinung:** Lass eine frische Claude-Session denselben Diff prüfen, ohne dein Ergebnis zu kennen, und vergleiche. Wo ihr verschieden urteilt, gehst du der Sache nach. Auch eine zweite KI kann irren.
6. **Mustertabelle (ab Stufe 5):** Führe eine Liste "Fehlertyp | wie oft | wie gefunden | neue Regel". Das ist auch ein starkes Ergebnis für Bewerbungen, weil es zeigt, dass du KI systematisch kontrollierst.

## Entscheidungen, die du treffen musst

- Wann reicht ein Überblick, wann musst du jede Zeile lesen? (Faustregel: Bei allem, was Zugriff, Daten oder den Cluster betrifft, jede Zeile.)
- Welche Beweise verlangst du, bevor du etwas übernimmst?
- Was lässt du die KI allein entscheiden, was nie?
