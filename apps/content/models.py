from django.conf import settings
from django.db import models
from django.urls import reverse
from markdownx.models import MarkdownxField


class Status(models.TextChoices):
    DRAFT = "draft", "Draft"
    PUBLISHED = "published", "Published"


class BaseContent(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    body = MarkdownxField(blank=True)
    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.DRAFT
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_set",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    @property
    def is_published(self) -> bool:
        return self.status == Status.PUBLISHED


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=Status.PUBLISHED)


class Page(BaseContent):
    show_in_nav = models.BooleanField(
        default=False,
        help_text="If enabled, this page appears in the site navigation.",
    )
    nav_order = models.PositiveIntegerField(default=0)

    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        ordering = ["nav_order", "title"]

    def get_absolute_url(self):
        return reverse("content:page_detail", kwargs={"slug": self.slug})


class Post(BaseContent):
    published_at = models.DateTimeField(null=True, blank=True)
    excerpt = models.CharField(
        max_length=300,
        blank=True,
        help_text="Optional short summary for listings.",
    )

    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        ordering = ["-published_at", "-created_at"]

    def get_absolute_url(self):
        return reverse("content:post_detail", kwargs={"slug": self.slug})
