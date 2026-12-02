from django.urls import path

from . import views
from .feeds import LatestPostsFeed

urlpatterns = [
    path("", views.home, name="home"),
    path("resume/", views.resume, name="resume"),
    path("projects/", views.project_list, name="project_list"),
    path("projects/<str:slug>/", views.project_detail, name="project_detail"),
    path("achievements/", views.achievement_list, name="achievement_list"),
    path("blog/", views.post_list, name="post_list"),
    path("blog/feed/", LatestPostsFeed(), name="post_feed"),
    path("blog/tag/<str:slug>/", views.post_list, name="post_tag"),
    path("blog/<str:slug>/", views.post_detail, name="post_detail"),
]
