# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: FastAPI Calculations App
# File: Dockerfile
# ----------------------------------------------------------
# Description:
# Production-ready Dockerfile for running the FastAPI
# Calculations application with JWT authentication and
# full BREAD functionality for the Final Project.
# ----------------------------------------------------------

FROM python:3.12-slim

# ----------------------------------------------------------
# Environment Configuration
# ----------------------------------------------------------
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/app \
    PATH="/home/appuser/.local/bin:$PATH"

WORKDIR /app

# ----------------------------------------------------------
# System Dependencies
# ----------------------------------------------------------
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        libpq-dev \
        postgresql-client \
        curl \
        nodejs \
        npm \
    && rm -rf /var/lib/apt/lists/*

# ----------------------------------------------------------
# Non-root User (Security Best Practice)
# ----------------------------------------------------------
RUN groupadd -r appgroup && \
    useradd -r -g appgroup appuser

# ----------------------------------------------------------
# Python Dependencies
# ----------------------------------------------------------
COPY requirements.txt .
RUN pip install --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt

# ----------------------------------------------------------
# Application Source
# ----------------------------------------------------------
COPY . /app
RUN chown -R appuser:appgroup /app

USER appuser

# ----------------------------------------------------------
# Networking & Healthcheck
# ----------------------------------------------------------
EXPOSE 8000

HEALTHCHECK --interval=20s --timeout=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# ----------------------------------------------------------
# Run FastAPI
# ----------------------------------------------------------
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "2"]
