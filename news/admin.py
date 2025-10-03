"""
Admin configuration for RSS sources, articles and digests.
"""

from __future__ import annotations

from django.contrib import admin, messages
from django.http import HttpResponseRedirect
from django.urls import path, reverse
from django.utils.html import format_html

from .models import Article, Digest, DigestArticle, NewsSource
from .tasks import fetch_all_feeds


@admin.register(NewsSource)
class NewsSourceAdmin(admin.ModelAdmin):
    list_display = ("name", "rss_url", "active", "article_count", "pull_feeds_button")
    list_filter = ("active",)
    search_fields = ("name", "rss_url")
    ordering = ["name"]
    readonly_fields = ("pull_feeds_button",)

    @admin.display(description="Articles")
    def article_count(self, obj: NewsSource) -> int:
        return obj.articles.count()

    @admin.display(description="")
    def pull_feeds_button(self, obj: NewsSource) -> str:
        url = reverse("admin:pull_feeds")
        return format_html(
            '<a class="button" href="{url}">Pull feeds now</a>',
            url=url,
        )

    def get_urls(self):
        urls = super().get_urls()
        custom = [
            path(
                "pull-feeds/",
                self.admin_site.admin_view(self.pull_feeds),
                name="pull_feeds",
            ),
        ]
        return custom + urls

    def pull_feeds(self, request):
        fetch_all_feeds.delay()
        self.message_user(request, "RSS feeds queued for fetching.", messages.SUCCESS)
        return HttpResponseRedirect(reverse("admin:news_newssource_changelist"))


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """Admin for individual articles."""

    list_display = ("title", "source_link", "published", "created_timestamp")
    list_filter = ("source", "published")
    search_fields = ("title", "summary")
    ordering = ["-published"]
    readonly_fields = ("link", "published", "summary", "source")

    @admin.display(description="Source")
    def source_link(self, obj: Article) -> str:
        """Clickable link to source admin."""
        url = obj.source.get_absolute_url()
        return format_html('<a href="{}">{}</a>', url, obj.source.name)

    @admin.display(description="Created")
    def created_timestamp(self, obj: Article) -> str:
        """Human-readable created time."""
        return obj.published.strftime("%Y-%m-%d %H:%M")


class DigestArticleInline(admin.TabularInline):
    """Inline editor for articles inside a digest."""

    model = DigestArticle
    extra = 1
    autocomplete_fields = ["article"]
    verbose_name = "Article"
    verbose_name_plural = "Articles"


@admin.register(Digest)
class DigestAdmin(admin.ModelAdmin):
    """Admin for editorial digests."""

    list_display = ("name", "created_at", "article_count")
    ordering = ["-created_at"]
    inlines = [DigestArticleInline]
    search_fields = ("name",)

    @admin.display(description="Articles")
    def article_count(self, obj: Digest) -> int:
        """Return number of articles in this digest."""
        return obj.digest_articles.count()


@admin.register(DigestArticle)
class DigestArticleAdmin(admin.ModelAdmin):
    """Standalone through-model admin (rarely used)."""

    list_display = ("digest", "article")
    list_select_related = ("digest", "article")
