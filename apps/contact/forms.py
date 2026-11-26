from django import forms
from django.utils.translation import gettext_lazy as _
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ("name", "email", "subject", "message")
        labels = {
            "name": _("Ismingiz"),
            "email": _("Email manzilingiz"),
            "subject": _("Mavzu"),
            "message": _("Xabar"),
        }
