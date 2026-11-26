from django.test import TestCase
from django.urls import reverse
from .models import Post, Tag


class BlogTests(TestCase):
    def setUp(self):
        self.tag = Tag.objects.create(name="Django", slug="django")
        self.published = Post.objects.create(
            title_uz="Django Docker bilan",
            slug="django-docker",
            excerpt_uz="Qisqa kirish",
            content_uz="# Salom\n**Markdown** matn.",
            is_published=True,
        )
        self.published.tags.add(self.tag)

        self.draft = Post.objects.create(
            title_uz="Qoralama",
            slug="qoralama",
            content_uz="Yashirin",
            is_published=False,
        )

    def test_blog_list_hides_drafts(self):
        response = self.client.get(reverse("blog:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Docker bilan")
        self.assertNotContains(response, "Qoralama")

    def test_blog_detail_increments_views_and_renders_markdown(self):
        url = reverse("blog:detail", args=[self.published.slug])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "<strong>Markdown</strong>", html=False)
        self.published.refresh_from_db()
        self.assertEqual(self.published.views_count, 1)

    def test_draft_detail_returns_404(self):
        url = reverse("blog:detail", args=[self.draft.slug])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)
