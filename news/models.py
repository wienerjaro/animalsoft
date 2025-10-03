"""
Data models for RSS sources, articles and editorial digests.
"""

from __future__ import annotations

from django.db import models
from django.urls import reverse


class NewsSource(models.Model):
    """RSS source that can be activated or paused."""

    name = models.CharField(max_length=120, help_text="Short name for the feed")
    rss_url = models.URLField(unique=True, help_text="Full URL to the RSS feed")
    active = models.BooleanField(
        default=True, help_text="Fetch articles from this source"
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "News source"
        verbose_name_plural = "News sources"

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse("admin:news_newssource_change", args=[self.pk])


class Article(models.Model):
    """Single article pulled from an RSS feed."""

    source = models.ForeignKey(
        NewsSource, on_delete=models.CASCADE, related_name="articles"
    )
    title = models.CharField(max_length=250)
    link = models.URLField(
        unique=True, help_text="Canonical article URL (duplicate guard)"
    )
    published = models.DateTimeField()
    summary = models.TextField(blank=True, help_text="Short description from RSS")

    class Meta:
        ordering = ["-published"]
        verbose_name = "Article"
        verbose_name_plural = "Articles"

    def __str__(self) -> str:
        return self.title

    def get_absolute_url(self) -> str:
        return reverse("admin:news_article_change", args=[self.pk])


class Digest(models.Model):
    """Editorial collection of articles (manual curating)."""

    name = models.CharField(max_length=120, help_text="Public name of the digest")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Digest"
        verbose_name_plural = "Digests"

    def __str__(self) -> str:
        return f"{self.name} ({self.created_at:%Y-%m-%d})"

    def get_absolute_url(self) -> str:
        return reverse("admin:news_digest_change", args=[self.pk])


class DigestArticle(models.Model):
    """Through-model: which articles belong to a digest."""

    digest = models.ForeignKey(
        Digest, on_delete=models.CASCADE, related_name="digest_articles"
    )
    article = models.ForeignKey(Article, on_delete=models.CASCADE)

    class Meta:
        unique_together = [("digest", "article")]
        verbose_name = "Digest article"
        verbose_name_plural = "Digest articles"

    def __str__(self) -> str:
        return f"{self.digest} → {self.article}"
