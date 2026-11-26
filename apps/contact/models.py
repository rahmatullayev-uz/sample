from django.db import models
from django.utils.translation import gettext_lazy as _


class ContactMessage(models.Model):
    name = models.CharField(max_length=120, verbose_name=_("Ism"))
    email = models.EmailField(verbose_name=_("Email"))
    subject = models.CharField(max_length=200, verbose_name=_("Mavzu"))
    message = models.TextField(verbose_name=_("Xabar"))
    is_read = models.BooleanField(default=False, verbose_name=_("O'qilgan"))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("Yuborilgan vaqt"))

    class Meta:
        ordering = ["-created_at"]
        verbose_name = _("Xabar")
        verbose_name_plural = _("Xabarlar")

    def __str__(self) -> str:
        return f"{self.name} — {self.subject}"
