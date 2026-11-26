from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import get_language, gettext_lazy as _


class LocalizedModelMixin(models.Model):
    """Provides language-aware field lookup with Uzbek/English fallback."""

    class Meta:
        abstract = True

    def get_localized(self, field_prefix: str) -> str:
        lang = (get_language() or "uz")[:2]
        for code in (lang, "uz", "en", "ru"):
            val = getattr(self, f"{field_prefix}_{code}", "")
            if val:
                return val
        return ""


class SiteProfile(LocalizedModelMixin):
    full_name = models.CharField(max_length=120, verbose_name=_("To'liq ism"))
    role_uz = models.CharField(max_length=150, verbose_name=_("Lavozim (UZ)"))
    role_en = models.CharField(max_length=150, blank=True, verbose_name=_("Lavozim (EN)"))
    role_ru = models.CharField(max_length=150, blank=True, verbose_name=_("Lavozim (RU)"))
    bio_uz = models.TextField(verbose_name=_("Bio (UZ)"))
    bio_en = models.TextField(blank=True, verbose_name=_("Bio (EN)"))
    bio_ru = models.TextField(blank=True, verbose_name=_("Bio (RU)"))
    avatar = models.ImageField(upload_to="profile/", blank=True, null=True, verbose_name=_("Rasm"))
    resume_pdf = models.FileField(upload_to="resume/", blank=True, null=True, verbose_name=_("Rezyume (PDF)"))
    email = models.EmailField(blank=True, verbose_name=_("Email"))
    github_url = models.URLField(blank=True, verbose_name="GitHub URL")
    linkedin_url = models.URLField(blank=True, verbose_name="LinkedIn URL")
    telegram_url = models.URLField(blank=True, verbose_name="Telegram URL")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Profil")
        verbose_name_plural = _("Profillar")

    def __str__(self) -> str:
        return self.full_name

    @property
    def role(self) -> str:
        return self.get_localized("role")

    @property
    def bio(self) -> str:
        return self.get_localized("bio")


class Skill(models.Model):
    class Category(models.TextChoices):
        BACKEND = "backend", _("Backend")
        FRONTEND = "frontend", _("Frontend")
        DATABASE = "database", _("Ma'lumotlar bazasi")
        DEVOPS = "devops", _("DevOps & Tools")
        OTHER = "other", _("Boshqa")

    name = models.CharField(max_length=80, verbose_name=_("Nomi"))
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.BACKEND,
        verbose_name=_("Kategoriya"),
    )
    level = models.PositiveSmallIntegerField(
        default=80,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        verbose_name=_("Daraja (%)"),
    )
    order = models.PositiveSmallIntegerField(default=0, verbose_name=_("Tartib"))

    class Meta:
        ordering = ["order", "name"]
        verbose_name = _("Ko'nikma")
        verbose_name_plural = _("Ko'nikmalar")

    def __str__(self) -> str:
        return f"{self.name} ({self.get_category_display()})"


class Experience(LocalizedModelMixin):
    company = models.CharField(max_length=120, verbose_name=_("Kompaniya"))
    position_uz = models.CharField(max_length=120, verbose_name=_("Lavozim (UZ)"))
    position_en = models.CharField(max_length=120, blank=True, verbose_name=_("Lavozim (EN)"))
    position_ru = models.CharField(max_length=120, blank=True, verbose_name=_("Lavozim (RU)"))
    description_uz = models.TextField(blank=True, verbose_name=_("Tavsif (UZ)"))
    description_en = models.TextField(blank=True, verbose_name=_("Tavsif (EN)"))
    description_ru = models.TextField(blank=True, verbose_name=_("Tavsif (RU)"))
    start_date = models.DateField(verbose_name=_("Boshlanish sanasi"))
    end_date = models.DateField(blank=True, null=True, verbose_name=_("Tugash sanasi"))
    is_current = models.BooleanField(default=False, verbose_name=_("Hozir ham ishlayman"))

    class Meta:
        ordering = ["-start_date"]
        verbose_name = _("Ish tajribasi")
        verbose_name_plural = _("Ish tajribalari")

    def __str__(self) -> str:
        return f"{self.company} — {self.position_uz}"

    @property
    def position(self) -> str:
        return self.get_localized("position")

    @property
    def description(self) -> str:
        return self.get_localized("description")


class Education(LocalizedModelMixin):
    institution = models.CharField(max_length=150, verbose_name=_("Muassasa"))
    degree_uz = models.CharField(max_length=150, verbose_name=_("Yo'nalish / Daraja (UZ)"))
    degree_en = models.CharField(max_length=150, blank=True, verbose_name=_("Yo'nalish / Daraja (EN)"))
    degree_ru = models.CharField(max_length=150, blank=True, verbose_name=_("Yo'nalish / Daraja (RU)"))
    start_year = models.PositiveSmallIntegerField(verbose_name=_("Boshlanish yili"))
    end_year = models.PositiveSmallIntegerField(blank=True, null=True, verbose_name=_("Tugash yili"))

    class Meta:
        ordering = ["-start_year"]
        verbose_name = _("Ta'lim")
        verbose_name_plural = _("Ta'lim")

    def __str__(self) -> str:
        return f"{self.institution} ({self.start_year})"

    @property
    def degree(self) -> str:
        return self.get_localized("degree")
