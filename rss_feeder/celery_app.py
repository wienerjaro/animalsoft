import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "rss_feeder.settings")

app = Celery("rss_feeder")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
