from django.test import TestCase
from django.urls import reverse
from .models import Category, Project


class PortfolioTests(TestCase):
    def setUp(self):
        self.cat = Category.objects.create(name_uz="Veb", name_en="Web", slug="web")
        self.project = Project.objects.create(
            category=self.cat,
            title_uz="Shaxsiy Sayt",
            title_en="Personal Site",
            slug="personal-site",
            summary_uz="Qisqa tavsif",
            description_uz="Batafsil tavsif",
            tech_stack="Python, Django, Docker",
            is_featured=True,
        )

    def test_tech_list(self):
        self.assertEqual(self.project.tech_list, ["Python", "Django", "Docker"])

    def test_project_list_and_filter(self):
        response = self.client.get(reverse("portfolio:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Shaxsiy Sayt")

        filtered = self.client.get(reverse("portfolio:list"), {"category": "web"})
        self.assertEqual(filtered.status_code, 200)
        self.assertContains(filtered, "Shaxsiy Sayt")

    def test_project_detail(self):
        response = self.client.get(reverse("portfolio:detail", args=[self.project.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Batafsil tavsif")
