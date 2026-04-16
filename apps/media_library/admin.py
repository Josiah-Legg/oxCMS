from django.contrib import admin
from django.utils.html import format_html

from .models import MediaItem


@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    list_display = ("title", "preview", "uploaded_by", "uploaded_at")
    list_filter = ("uploaded_at", "uploaded_by")
    search_fields = ("title", "alt_text", "file")
    readonly_fields = ("uploaded_at", "preview")

    def preview(self, obj: MediaItem) -> str:
        if obj.is_image and obj.file:
            return format_html(
                '<img src="{}" style="max-height:60px;max-width:120px;" alt="{}" />',
                obj.file.url,
                obj.alt_text or obj.title,
            )
        if obj.file:
            return format_html('<a href="{}">download</a>', obj.file.url)
        return "—"

    preview.short_description = "Preview"

    def save_model(self, request, obj, form, change):
        if not obj.uploaded_by_id:
            obj.uploaded_by = request.user
        super().save_model(request, obj, form, change)
