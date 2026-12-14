# Base image with a fixed version (never "latest"): Python 3.12.16 on Debian 13 (trixie)
FROM python:3.12.16-slim-trixie

# No .pyc files, log lines appear immediately, Python finds our package in /app/src
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

WORKDIR /app

# Own user without special rights; numeric ID so Kubernetes can check "not root"
RUN useradd --system --uid 10001 --no-create-home collector

# Install the libraries in exactly the versions from uv.lock, checked by their hashes.
# uv is only borrowed for this step and does not end up in the image.
COPY pyproject.toml uv.lock ./
RUN --mount=from=ghcr.io/astral-sh/uv:0.13.13,source=/uv,target=/bin/uv \
    uv export --frozen --no-dev --no-emit-project --output-file /tmp/requirements.txt \
    && uv pip install --system --no-cache --require-hashes --requirement /tmp/requirements.txt \
    && rm /tmp/requirements.txt

# Only the program code (see .dockerignore); owned by root, so the program cannot change itself
COPY src/ ./src/

USER 10001

# Run once and exit (CronJob, ADR 0003)
CMD ["python", "-m", "bergvision.collector"]
