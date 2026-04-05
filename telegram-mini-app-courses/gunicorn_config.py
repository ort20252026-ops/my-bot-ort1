import os

# Gunicorn конфигурация для Render
bind = f"0.0.0.0:{os.environ.get('PORT', 5000)}"
workers = 4
worker_class = "sync"
timeout = 120
access_log = "-"
error_log = "-"
loglevel = "info"
