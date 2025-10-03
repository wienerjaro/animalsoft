"""
Management command for idempotent seeding of RSS news sources.
"""

from __future__ import annotations

from typing import Any

from django.core.management.base import BaseCommand, CommandParser
from django.db import transaction

from news.models import NewsSource


class Command(BaseCommand):
    """Create initial RSS feeds if they do not exist."""

    help = "Seed initial RSS feeds (idempotent)."

    def add_arguments(self, parser: CommandParser) -> None:
        """Register CLI arguments."""
        parser.add_argument(
            "--url",
            type=str,
            default="https://www.djangoproject.com/rss/weblog/",
            help="RSS URL to seed (default: Django weblog).",
        )
        parser.add_argument(
            "--name",
            type=str,
            default="Django News",
            help="Display name for the feed.",
        )

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        """Execute seeding logic."""
        url: str = options["url"]
        name: str = options["name"]

        source, created = NewsSource.objects.get_or_create(
            rss_url=url,
            defaults={"name": name, "active": True},
        )

        if created:
            self.stdout.write(self.style.SUCCESS(f'Feed "{name}" created ({url}).'))
        else:
            self.stdout.write(
                self.style.WARNING(f'Feed "{name}" already exists – skipped.')
            )
