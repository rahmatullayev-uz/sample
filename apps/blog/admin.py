from django.contrib import admin
from .models import Post, Tag


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title_uz", "is_published", "published_at", "views_count")
    list_filter = ("is_published", "tags")
    search_fields = ("title_uz", "title_en", "content_uz")
    prepopulated_fields = {"slug": ("title_uz",)}
    filter_horizontal = ("tags",)
    readonly_fields = ("views_count", "created_at", "updated_at")
