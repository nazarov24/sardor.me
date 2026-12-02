from itertools import groupby

from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Achievement, Education, Experience, Post, Project, Skill, Tag


def _skills_grouped():
    order = [code for code, _ in Skill.CATEGORY_CHOICES]
    labels = dict(Skill.CATEGORY_CHOICES)
    skills = sorted(Skill.objects.all(), key=lambda s: (order.index(s.category), s.order, s.name))
    return [(labels[cat], list(items)) for cat, items in groupby(skills, key=lambda s: s.category)]


def home(request):
    return render(request, "portfolio/home.html", {
        "skills": _skills_grouped(),
        "experiences": Experience.objects.all(),
        "projects": Project.objects.filter(featured=True)[:4],
        "achievements": Achievement.objects.filter(is_published=True)[:4],
        "posts": Post.published.all()[:3],
    })


def resume(request):
    return render(request, "portfolio/resume.html", {
        "skills": _skills_grouped(),
        "experiences": Experience.objects.all(),
        "educations": Education.objects.all(),
        "projects": Project.objects.all(),
        "achievements": Achievement.objects.filter(is_published=True),
    })


def project_list(request):
    return render(request, "portfolio/project_list.html", {"projects": Project.objects.all()})


def project_detail(request, slug):
    return render(request, "portfolio/project_detail.html", {"project": get_object_or_404(Project, slug=slug)})


def achievement_list(request):
    kind = request.GET.get("kind", "")
    qs = Achievement.objects.filter(is_published=True)
    kinds_present = set(qs.values_list("kind", flat=True))
    if kind:
        qs = qs.filter(kind=kind)
    return render(request, "portfolio/achievement_list.html", {
        "achievements": qs,
        "kinds": [(k, label) for k, label in Achievement.KIND_CHOICES if k in kinds_present],
        "active_kind": kind,
    })


def post_list(request, slug=None):
    qs = Post.published.prefetch_related("tags")
    tag = None
    if slug:
        tag = get_object_or_404(Tag, slug=slug)
        qs = qs.filter(tags=tag)
    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(title__icontains=q) | qs.filter(body__icontains=q)
    page = Paginator(qs.distinct(), 10).get_page(request.GET.get("page"))
    return render(request, "portfolio/post_list.html", {
        "page": page,
        "tag": tag,
        "q": q,
        "tags": Tag.objects.filter(posts__is_published=True).distinct(),
    })


def post_detail(request, slug):
    post = get_object_or_404(Post.published, slug=slug)
    return render(request, "portfolio/post_detail.html", {"post": post})
