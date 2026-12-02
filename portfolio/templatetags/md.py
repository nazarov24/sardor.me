import markdown as md_lib
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def markdown(text):
    """Render Markdown. Content is written only by the site admin, so raw HTML is allowed."""
    return mark_safe(md_lib.markdown(text or "", extensions=["fenced_code", "tables", "sane_lists", "nl2br"]))


@register.filter
def period(obj):
    """'Dec 2024 — present' style range for Experience/Education."""
    months = ["янв", "фев", "мар", "апр", "май", "июн", "июл", "авг", "сен", "окт", "ноя", "дек"]

    def fmt(d):
        return f"{months[d.month - 1]} {d.year}"

    end = fmt(obj.end_date) if obj.end_date else "наст. время"
    return f"{fmt(obj.start_date)} — {end}"
