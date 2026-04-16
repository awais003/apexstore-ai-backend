import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")

app = Celery("apexstore_backend")

# 2. LOAD from Django settings exclusively
app.config_from_object("django.conf:settings", namespace="CELERY")

app.autodiscover_tasks()
