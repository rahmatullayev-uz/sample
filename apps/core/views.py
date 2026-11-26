from collections import defaultdict
from django.shortcuts import render
from apps.blog.models import Post
from apps.portfolio.models import Project
from .models import Education, Experience, Skill


def home(request):
    featured_projects = Project.objects.select_related("category").filter(is_featured=True)[:4]
    if not featured_projects:
        featured_projects = Project.objects.select_related("category")[:4]
    latest_posts = Post.objects.prefetch_related("tags").filter(is_published=True)[:3]
    skills = Skill.objects.all()[:12]
    return render(
        request,
        "core/home.html",
        {
            "featured_projects": featured_projects,
            "latest_posts": latest_posts,
            "skills": skills,
        },
    )


def about(request):
    grouped_skills = defaultdict(list)
    for skill in Skill.objects.all():
        grouped_skills[skill.get_category_display()].append(skill)

    return render(
        request,
        "core/about.html",
        {
            "grouped_skills": dict(grouped_skills),
            "experiences": Experience.objects.all(),
            "educations": Education.objects.all(),
        },
    )
