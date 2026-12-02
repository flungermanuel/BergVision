import time
from datetime import datetime, timezone

# Platzhalter-Sammler: holt noch keine echten Daten (kommt in Modul 7).
while True:
    jetzt = datetime.now(timezone.utc).isoformat()
    print(f"[{jetzt}] Sammler laeuft", flush=True)
    time.sleep(5)
