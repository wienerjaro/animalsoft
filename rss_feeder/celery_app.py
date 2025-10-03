import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "rss_feeder.settings")

app = Celery("rss_feeder")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()

app.conf.beat_schedule = {
    "fetch-feeds-every-15-min": {
        "task": "news.tasks.fetch_all_feeds",
        "schedule": 15 * 60,  # seconds
    },
}
