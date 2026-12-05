# ADR 0007: SRE-Agent – Ort, Rechte, Modell (grob)

- **Status:** angenommen (grob; Etappe 3 ist bis Juni nicht eingeplant, E-10)
- **Datum:** 06.12.2026
- **Betrifft:** F-22, F-23, Q-07, Q-08, R-07, QZ-1, QZ-5, Risiko T3

## Kontext
Ein Python-Skript nutzt ein lokales Sprachmodell (Ollama) und 3 Werkzeuge (Metriken abfragen, Logs lesen, Pod-Status prüfen), um die Ursache eines Chaos-Szenarios zu vermuten. Brief: Ollama außerhalb des Clusters und nur während einer Untersuchung; der Agent darf nur lesen. Doku geprüft 06.12.2026: Ollama v0.40.21; Tool Calling über `/api/chat` und die Python-Bibliothek `ollama` unterstützt; Modelle bleiben standardmäßig 5 Minuten geladen.

## Möglichkeiten und Entscheidungen
| Frage | Möglichkeiten | Entscheidung |
|---|---|---|
| Ort | (a) Python-Skript auf dem Laptop neben Ollama · (b) Pod im Cluster | **(a)**: kein zusätzlicher Dienst im Cluster, RAM nur während einer Untersuchung |
| Rechte | (a) fertige ClusterRole `view` · (b) eigene Role: nur `get`/`list` auf Pods und Pod-Logs | **(b)**: `view` erlaubt mehr als nötig, und ob `view` Pod-Logs enthält, ist in der Doku nicht eindeutig |
| Modell | – | **offen** bis zum Ollama-Test (Backlog OT, W17); Kandidaten: Modelle mit Tag "tools", höchstens etwa 8 GB |
| Werkzeuge | laut Brief | Metriken (nur Abfragen an Prometheus), Logs, Pod-Status; kein Werkzeug schreibt |

## Begründung
**In meinen Worten:** Der Agent hat gar nicht das Recht zu löschen; versucht er es, kommt ein Fehler zurück. Das ist Least Privilege mit RBAC, und der Cluster verhindert den Schaden, nicht der Agent selbst. Die Vorschläge der KI übernehme ich.

## Folgen
- Eigener ServiceAccount mit eigener Role; Test für R-07: Löschversuch mit diesem Zugang → "forbidden".
- Der Zugang (Token) liegt nur lokal, nie im Git (R-06).
- Modell nach jeder Untersuchung entladen (`ollama stop` oder `keep_alive: 0`).
- "Metriken nur lesend" gilt nur, weil das Werkzeug ausschließlich Abfragen schickt; Prometheus selbst kennt keine Benutzerrechte.
- **Unsicher:** ob ein kleines Modell ohne eigene Grafikkarte Q-08 (≤ 2 min) schafft (T3); wird im Ollama-Test gemessen.

## Quellen
- https://github.com/ollama/ollama/releases
- https://docs.ollama.com/capabilities/tool-calling
- https://docs.ollama.com/faq
- https://kubernetes.io/docs/reference/access-authn-authz/rbac/
(alle abgerufen 06.12.2026)
