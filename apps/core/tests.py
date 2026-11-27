import tempfile
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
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

    def test_media_upload_and_serve_when_debug_false(self):
        import importlib
        from django.urls import clear_url_caches
        import config.urls

        gif_bytes = (
            b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff"
            b"!\xf9\x04\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01"
            b"\x00\x00\x02\x02D\x01\x00;"
        )
        uploaded = SimpleUploadedFile("avatar.gif", gif_bytes, content_type="image/gif")
        with tempfile.TemporaryDirectory() as tmp_dir:
            with override_settings(MEDIA_ROOT=tmp_dir, DEBUG=False):
                importlib.reload(config.urls)
                clear_url_caches()
                try:
                    self.profile.avatar = uploaded
                    self.profile.save()
                    response = self.client.get(self.profile.avatar.url)
                    try:
                        self.assertEqual(response.status_code, 200)
                    finally:
                        response.close()
                finally:
                    importlib.reload(config.urls)
                    clear_url_caches()
