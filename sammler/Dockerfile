# Basis-Image mit fester Version (nie "latest")
FROM python:3.12-slim

# Arbeitsordner im Container
WORKDIR /app

# Unser Programm ins Image kopieren
COPY sammler.py .

# Was beim Start des Containers ausgefuehrt wird
CMD ["python", "sammler.py"]
