from django.shortcuts import get_object_or_404, render
from .models import Category, Project


def project_list(request):
    category_slug = request.GET.get("category", "").strip()
    projects = Project.objects.select_related("category").all()
    active_category = None
    if category_slug:
        active_category = get_object_or_404(Category, slug=category_slug)
        projects = projects.filter(category=active_category)

    return render(
        request,
        "portfolio/project_list.html",
        {
            "projects": projects,
            "categories": Category.objects.all(),
            "active_category": active_category,
        },
    )


def project_detail(request, slug):
    project = get_object_or_404(Project.objects.select_related("category"), slug=slug)
    return render(request, "portfolio/project_detail.html", {"project": project})
