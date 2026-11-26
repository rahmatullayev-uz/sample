import markdown as md
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter(name="render_markdown")
def render_markdown(value: str) -> str:
    """Render admin-authored Markdown content to HTML."""
    if not value:
        return ""
    html = md.markdown(value, extensions=["fenced_code", "tables", "nl2br"])
    return mark_safe(html)
