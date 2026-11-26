from django.test import TestCase
from django.urls import reverse
from django.utils import translation
from .models import SiteProfile, Skill


class CoreViewsTests(TestCase):
    def setUp(self):
        self.profile = SiteProfile.objects.create(
            full_name="Sardor Rahmatullayev",
            role_uz="Backend Dasturchi",
            role_en="Backend Developer",
            bio_uz="Django va PostgreSQL bo'yicha mutaxassis.",
            bio_en="Specialist in Django and PostgreSQL.",
        )
        Skill.objects.create(name="Python", category=Skill.Category.BACKEND, level=95)

    def test_localized_lookup(self):
        with translation.override("en"):
            self.assertEqual(self.profile.role, "Backend Developer")
        with translation.override("ru"):
            # Falls back to _uz when _ru is empty
            self.assertEqual(self.profile.role, "Backend Dasturchi")

    def test_home_page_renders(self):
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sardor Rahmatullayev")
        self.assertContains(response, "Python")

    def test_about_page_renders(self):
        response = self.client.get(reverse("core:about"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python")
