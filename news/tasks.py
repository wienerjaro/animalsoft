"""
Celery tasks for fetching RSS feeds.

Tasks are idempotent – re-running does not create duplicate articles.
"""

from __future__ import annotations

from datetime import datetime

import feedparser
from celery import shared_task
from django.utils import timezone

from .models import Article, NewsSource


@shared_task
def fetch_all_feeds() -> None:
    """
    Queue a fetch job for every active RSS source.
    """
    for src in NewsSource.objects.filter(active=True).only("pk"):
        fetch_single_feed.delay(src.id)


@shared_task
def fetch_single_feed(source_id: int) -> None:
    """
    Download and store articles from one RSS source.
    """
    src: NewsSource = NewsSource.objects.get(pk=source_id)

    # download and parse feed
    feed = feedparser.parse(src.rss_url)

    for entry in feed.entries:
        # skip duplicate links
        if Article.objects.filter(link=entry.link).exists():
            continue

        # use feed date or now
        pub_struct: tuple[int, ...] | None = entry.get("published_parsed")
        published = (
            timezone.make_aware(
                datetime(
                    pub_struct[0],
                    pub_struct[1],
                    pub_struct[2],
                    pub_struct[3],
                    pub_struct[4],
                    pub_struct[5],
                )
            )
            if pub_struct
            else timezone.now()
        )

        # create article
        Article.objects.create(
            source=src,
            title=entry.title,
            link=entry.link,
            published=published,
            summary=getattr(entry, "summary", ""),
        )
