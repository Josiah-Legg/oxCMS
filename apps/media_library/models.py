from pathlib import Path

from django.conf import settings
from django.db import models


def upload_to(instance, filename: str) -> str:
    return f"uploads/{Path(filename).name}"


class MediaItem(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to=upload_to)
    alt_text = models.CharField(
        max_length=255,
        blank=True,
        help_text="Describe the image for screen readers and SEO.",
    )
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="media_items",
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return self.title

    @property
    def is_image(self) -> bool:
        if not self.file:
            return False
        ext = Path(self.file.name).suffix.lower().lstrip(".")
        return ext in {"jpg", "jpeg", "png", "gif", "webp", "svg"}
