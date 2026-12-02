from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Post, Project


class StaticSitemap(Sitemap):
    def items(self):
        return ["home", "resume", "project_list", "achievement_list", "post_list"]

    def location(self, item):
        return reverse(item)


class PostSitemap(Sitemap):
    def items(self):
        return Post.published.all()

    def lastmod(self, obj):
        return obj.updated_at


class ProjectSitemap(Sitemap):
    def items(self):
        return Project.objects.all()


SITEMAPS = {"static": StaticSitemap, "posts": PostSitemap, "projects": ProjectSitemap}
