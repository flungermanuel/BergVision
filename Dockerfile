# Base image with a fixed version (never "latest"): Python 3.12.16 on Debian 13 (trixie)
FROM python:3.12.16-slim-trixie

# No .pyc files, log lines appear immediately, Python finds our package in /app/src
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

WORKDIR /app

# Own user without special rights; numeric ID so Kubernetes can check "not root"
RUN useradd --system --uid 10001 --no-create-home collector

# Only the program code (see .dockerignore); owned by root, so the program cannot change itself
COPY src/ ./src/

USER 10001

# Run once and exit (CronJob, ADR 0003)
CMD ["python", "-m", "bergvision.collector"]
