from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from apps.core.models import LocalizedModelMixin


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name=_("Nomi"))
    slug = models.SlugField(max_length=60, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = _("Teg")
        verbose_name_plural = _("Teglar")

    def __str__(self) -> str:
        return self.name


class Post(LocalizedModelMixin):
    title_uz = models.CharField(max_length=200, verbose_name=_("Sarlavha (UZ)"))
    title_en = models.CharField(max_length=200, blank=True, verbose_name=_("Sarlavha (EN)"))
    title_ru = models.CharField(max_length=200, blank=True, verbose_name=_("Sarlavha (RU)"))
    slug = models.SlugField(max_length=220, unique=True)
    excerpt_uz = models.CharField(max_length=350, blank=True, verbose_name=_("Qisqa mazmun (UZ)"))
    excerpt_en = models.CharField(max_length=350, blank=True, verbose_name=_("Qisqa mazmun (EN)"))
    excerpt_ru = models.CharField(max_length=350, blank=True, verbose_name=_("Qisqa mazmun (RU)"))
    content_uz = models.TextField(verbose_name=_("Matn Markdown (UZ)"))
    content_en = models.TextField(blank=True, verbose_name=_("Matn Markdown (EN)"))
    content_ru = models.TextField(blank=True, verbose_name=_("Matn Markdown (RU)"))
    cover_image = models.ImageField(upload_to="blog/", blank=True, null=True, verbose_name=_("Muqova rasmi"))
    tags = models.ManyToManyField(Tag, blank=True, related_name="posts", verbose_name=_("Teglar"))
    is_published = models.BooleanField(default=False, verbose_name=_("Nashr qilingan"))
    published_at = models.DateTimeField(blank=True, null=True, verbose_name=_("Nashr sanasi"))
    views_count = models.PositiveIntegerField(default=0, verbose_name=_("Ko'rishlar soni"))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at", "-created_at"]
        verbose_name = _("Maqola")
        verbose_name_plural = _("Maqolalar")

    def __str__(self) -> str:
        return self.title_uz

    def save(self, *args, **kwargs):
        if self.is_published and self.published_at is None:
            self.published_at = timezone.now()
        super().save(*args, **kwargs)

    @property
    def title(self) -> str:
        return self.get_localized("title")

    @property
    def excerpt(self) -> str:
        return self.get_localized("excerpt")

    @property
    def content(self) -> str:
        return self.get_localized("content")
