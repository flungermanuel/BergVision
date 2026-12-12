# Schritt 7: Tagebuch
Drei Zeilen pro Scheibe: was, warum, gelernt.

## 1a: Cluster mit einem Node (12.12.2026)
- **Was:** kind-Cluster aus `cluster/kind-config.yaml` erstellt; ein Node, `Ready`, Kubernetes v1.37.0. Node gestoppt und gestartet, einen `coredns`-Pod gelöscht.
- **Warum:** Alles Weitere läuft in diesem Cluster; ob er unter Windows läuft, war ein großes Risiko (T4).
- **Gelernt:** `Ready` ist die letzte gespeicherte Meldung: Direkt nach dem Neustart stand es schon da, obwohl mehrere Pods noch nicht bereit waren. Ein gelöschter Pod wird durch einen neuen mit anderem Namen ersetzt.

## 1b: Sammler läuft einmal als Pod (12.12.2026)
- **Was:** Der Sammler holt die Temperatur von Obergurgl und schreibt sie ins Log; Image 0.2.0 per `kind load`, Pod aus `k8s/collector-pod.yaml`. Gebrochen mit falschem Image-Namen.
- **Warum:** Erster echter Messwert, und zeigt früh, ob die Quelle so liefert wie erwartet (T2).
- **Gelernt:** Ein einzelner Pod wird nicht ersetzt. Der Node hat ein eigenes Image-Lager. Der neueste Wert kann beim Abruf noch fehlen.
