from django.contrib import admin
from markdownx.admin import MarkdownxModelAdmin

from .models import Page, Post


@admin.register(Page)
class PageAdmin(MarkdownxModelAdmin):
    list_display = ("title", "slug", "status", "show_in_nav", "updated_at")
    list_filter = ("status", "show_in_nav")
    search_fields = ("title", "slug", "body")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at", "updated_at")

    def save_model(self, request, obj, form, change):
        if not obj.author_id:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(Post)
class PostAdmin(MarkdownxModelAdmin):
    list_display = ("title", "slug", "status", "published_at", "author", "updated_at")
    list_filter = ("status", "published_at", "author")
    search_fields = ("title", "slug", "body", "excerpt")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "published_at"

    def save_model(self, request, obj, form, change):
        if not obj.author_id:
            obj.author = request.user
        super().save_model(request, obj, form, change)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser or request.user.groups.filter(
            name__in=["Admin", "Editor"]
        ).exists():
            return qs
        return qs.filter(author=request.user)
