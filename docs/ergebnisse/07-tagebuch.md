# Schritt 7: Tagebuch
Drei Zeilen pro Scheibe: was, warum, gelernt.

## 1a: Cluster mit einem Node (12.12.2026)
- **Was:** kind-Cluster aus `cluster/kind-config.yaml` erstellt; ein Node, `Ready`, Kubernetes v1.37.0. Node gestoppt und gestartet, einen `coredns`-Pod gelöscht.
- **Warum:** Alles Weitere läuft in diesem Cluster; ob er unter Windows läuft, war ein großes Risiko (T4).
- **Gelernt:** `Ready` ist die letzte gespeicherte Meldung: Direkt nach dem Neustart stand es schon da, obwohl mehrere Pods noch nicht bereit waren. Ein gelöschter Pod wird durch einen neuen mit anderem Namen ersetzt.
