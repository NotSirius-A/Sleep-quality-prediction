# Source: https://medium.com/@lorenzouriel/dockerfile-for-production-ready-python-projects-424d1624855c

# Stage 1 — Build
FROM python:3.13-slim AS build

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first for caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2 — Production
FROM python:3.13-slim

WORKDIR /app

# Copy installed dependencies from build stage
COPY --from=build /usr/local/lib/python3.13/site-packages /usr/local/lib/python3.13/site-packages
COPY --from=build /usr/local/bin /usr/local/bin

# Create non-root user for security
RUN useradd -m -u 1000 pythonuser && \
    mkdir -p /app && \
    mkdir -p /models && \
    chown -R pythonuser:pythonuser /app && \
    chown -R pythonuser:pythonuser /models

# Copy the models
COPY --chown=pythonuser:pythonuser ./ML_models /models

# Copy application code
COPY --chown=pythonuser:pythonuser ./src .

# Set environment variable for production
ENV PYTHONUNBUFFERED=1

# Switch to non-root user
USER pythonuser

CMD ["gunicorn", "wsgi:app", "--bind", "0.0.0.0:8000"]
