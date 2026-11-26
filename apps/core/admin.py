from django.contrib import admin
from .models import Education, Experience, SiteProfile, Skill


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "role_uz", "email", "updated_at")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "level", "order")
    list_filter = ("category",)
    list_editable = ("level", "order")
    search_fields = ("name",)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("company", "position_uz", "start_date", "end_date", "is_current")
    list_filter = ("is_current",)
    search_fields = ("company", "position_uz", "position_en")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("institution", "degree_uz", "start_year", "end_year")
    search_fields = ("institution", "degree_uz")
