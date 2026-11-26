from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.core.models import LocalizedModelMixin


class Category(LocalizedModelMixin):
    name_uz = models.CharField(max_length=80, verbose_name=_("Nomi (UZ)"))
    name_en = models.CharField(max_length=80, blank=True, verbose_name=_("Nomi (EN)"))
    name_ru = models.CharField(max_length=80, blank=True, verbose_name=_("Nomi (RU)"))
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        ordering = ["name_uz"]
        verbose_name = _("Kategoriya")
        verbose_name_plural = _("Kategoriyalar")

    def __str__(self) -> str:
        return self.name_uz

    @property
    def name(self) -> str:
        return self.get_localized("name")


class Project(LocalizedModelMixin):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="projects",
        verbose_name=_("Kategoriya"),
    )
    title_uz = models.CharField(max_length=150, verbose_name=_("Sarlavha (UZ)"))
    title_en = models.CharField(max_length=150, blank=True, verbose_name=_("Sarlavha (EN)"))
    title_ru = models.CharField(max_length=150, blank=True, verbose_name=_("Sarlavha (RU)"))
    slug = models.SlugField(max_length=170, unique=True)
    summary_uz = models.CharField(max_length=300, verbose_name=_("Qisqa tavsif (UZ)"))
    summary_en = models.CharField(max_length=300, blank=True, verbose_name=_("Qisqa tavsif (EN)"))
    summary_ru = models.CharField(max_length=300, blank=True, verbose_name=_("Qisqa tavsif (RU)"))
    description_uz = models.TextField(verbose_name=_("Batafsil (UZ)"))
    description_en = models.TextField(blank=True, verbose_name=_("Batafsil (EN)"))
    description_ru = models.TextField(blank=True, verbose_name=_("Batafsil (RU)"))
    image = models.ImageField(upload_to="portfolio/", blank=True, null=True, verbose_name=_("Rasm"))
    tech_stack = models.CharField(
        max_length=255,
        help_text=_("Vergul bilan ajrating: Python, Django, PostgreSQL, Docker"),
        verbose_name=_("Texnologiyalar"),
    )
    live_url = models.URLField(blank=True, verbose_name="Live URL")
    github_url = models.URLField(blank=True, verbose_name="GitHub URL")
    is_featured = models.BooleanField(default=False, verbose_name=_("Bosh sahifada ko'rsatish"))
    order = models.PositiveSmallIntegerField(default=0, verbose_name=_("Tartib"))
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]
        verbose_name = _("Loyiha")
        verbose_name_plural = _("Loyihalar")

    def __str__(self) -> str:
        return self.title_uz

    @property
    def title(self) -> str:
        return self.get_localized("title")

    @property
    def summary(self) -> str:
        return self.get_localized("summary")

    @property
    def description(self) -> str:
        return self.get_localized("description")

    @property
    def tech_list(self) -> list[str]:
        return [t.strip() for t in self.tech_stack.split(",") if t.strip()]
