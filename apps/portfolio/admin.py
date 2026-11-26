from django.contrib import admin
from .models import Category, Project


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name_uz", "name_en", "slug")
    prepopulated_fields = {"slug": ("name_uz",)}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title_uz", "category", "is_featured", "order", "created_at")
    list_filter = ("category", "is_featured")
    list_editable = ("is_featured", "order")
    search_fields = ("title_uz", "title_en", "tech_stack")
    prepopulated_fields = {"slug": ("title_uz",)}
