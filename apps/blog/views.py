from django.core.paginator import Paginator
from django.db.models import F, Q
from django.shortcuts import get_object_or_404, render
from .models import Post, Tag


def post_list(request):
    tag_slug = request.GET.get("tag", "").strip()
    query = request.GET.get("q", "").strip()

    posts = Post.objects.prefetch_related("tags").filter(is_published=True)
    active_tag = None

    if tag_slug:
        active_tag = get_object_or_404(Tag, slug=tag_slug)
        posts = posts.filter(tags=active_tag)

    if query:
        posts = posts.filter(
            Q(title_uz__icontains=query)
            | Q(title_en__icontains=query)
            | Q(title_ru__icontains=query)
            | Q(excerpt_uz__icontains=query)
            | Q(excerpt_en__icontains=query)
            | Q(excerpt_ru__icontains=query)
        )

    paginator = Paginator(posts, 6)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(
        request,
        "blog/post_list.html",
        {
            "page_obj": page_obj,
            "tags": Tag.objects.all(),
            "active_tag": active_tag,
            "query": query,
        },
    )


def post_detail(request, slug):
    post = get_object_or_404(Post.objects.prefetch_related("tags"), slug=slug, is_published=True)
    Post.objects.filter(pk=post.pk).update(views_count=F("views_count") + 1)
    post.refresh_from_db(fields=["views_count"])
    return render(request, "blog/post_detail.html", {"post": post})
