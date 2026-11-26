from .models import SiteProfile


def site_profile(request):
    """Inject the primary SiteProfile into every template context."""
    return {"profile": SiteProfile.objects.first()}
