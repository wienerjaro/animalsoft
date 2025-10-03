"""
Management command: manually enqueue RSS fetch tasks.
"""

from __future__ import annotations

from typing import Any

from django.core.management.base import BaseCommand, CommandParser

from news.tasks import fetch_all_feeds


class Command(BaseCommand):
    help = "Enqueue RSS fetch tasks for all active sources."

    def add_arguments(self, parser: CommandParser) -> None:
        """Optional --now flag to run synchronously."""
        parser.add_argument(
            "--now",
            action="store_true",
            help="Run fetch synchronously instead of enqueuing background tasks",
        )

    def handle(self, *, now: bool, **options: Any) -> None:
        """Execute command."""
        if now:
            fetch_all_feeds()
            self.stdout.write(self.style.SUCCESS("RSS fetch enqueued"))
        else:
            fetch_all_feeds.apply_async()  # explicit queue
            self.stdout.write(self.style.SUCCESS("RSS fetch scheduled (async)"))
