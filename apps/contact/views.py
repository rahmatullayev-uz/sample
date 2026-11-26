from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils.translation import gettext as _
from .forms import ContactForm
from .services import send_telegram_notification


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_msg = form.save()
            send_telegram_notification(contact_msg)
            messages.success(request, _("Xabaringiz muvaffaqiyatli yuborildi! Tez orada javob beraman."))
            return redirect("contact:contact")
    else:
        form = ContactForm()

    return render(request, "contact/contact.html", {"form": form})
