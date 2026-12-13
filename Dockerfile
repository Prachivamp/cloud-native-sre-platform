# Base image
FROM python:3.12-slim

# Runtime environment configuration
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_ENV=production \
    GUNICORN_BIND=0.0.0.0:8000 \
    WEB_CONCURRENCY=2

# Application working directory
WORKDIR /app

# Install production dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create a non-root application user
RUN groupadd --gid 10001 appgroup && \
    useradd --uid 10001 --gid appgroup \
    --create-home appuser

# Copy application source and configuration
COPY app/ ./app/
COPY gunicorn.conf.py .

# Run application as a non-root user
USER appuser

# Document application port
EXPOSE 8000

# Start the production application server
CMD ["gunicorn", "-c", "gunicorn.conf.py", "app.main:app"]

# Automated application health check
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "import urllib.request; response = urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2); raise SystemExit(0 if response.status == 200 else 1)"]
