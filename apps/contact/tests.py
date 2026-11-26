from unittest.mock import patch
from django.test import TestCase
from django.urls import reverse
from .models import ContactMessage


class ContactTests(TestCase):
    @patch("apps.contact.views.send_telegram_notification")
    def test_contact_form_submission(self, mock_notify):
        response = self.client.post(
            reverse("contact:contact"),
            {
                "name": "Ali",
                "email": "ali@example.com",
                "subject": "Hamkorlik",
                "message": "Salom, loyiha bo'yicha yozayotgan edim.",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)
        mock_notify.assert_called_once()
