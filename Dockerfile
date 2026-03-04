# ─────────────────────────────────────────────────────────────
#  ID-Networkers Combined Lab 3 — The Command Center
#  Multi-stage: Dockerfile
# ─────────────────────────────────────────────────────────────
FROM python:3.11-slim

LABEL maintainer="ID-Networkers Training Labs"
LABEL description="Combined Lab 3 – SSTI + Command Injection"

# Install ping (iputils-ping) so the "Network Diagnostic Tool" works
RUN apt-get update \
    && apt-get install -y --no-install-recommends iputils-ping \
    && rm -rf /var/lib/apt/lists/*

# Create the non-standard flag directory
RUN mkdir -p /secret
COPY secret/flag.txt /secret/flag.txt
RUN chmod 444 /secret/flag.txt

# Application setup
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ /app/

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
