import os

# Server binding
bind = os.getenv("GUNICORN_BIND", "127.0.0.1:8000")

# Worker configuration
workers = int(os.getenv("WEB_CONCURRENCY", "2"))
worker_class = "sync"

# Timeout configuration
timeout = 30
graceful_timeout = 30

# Logging configuration
accesslog = "-"
errorlog = "-"
loglevel = "info"
