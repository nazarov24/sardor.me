from django.conf import settings
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path, re_path
from django.views.static import serve

from portfolio.sitemaps import SITEMAPS

admin.site.site_header = "Портфолио — админка"
admin.site.site_title = "Портфолио"
admin.site.index_title = "Управление контентом"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("sitemap.xml", sitemap, {"sitemaps": SITEMAPS}, name="sitemap"),
    path("", include("portfolio.urls")),
    # Uploaded files (avatar, certificates, covers). Small personal site, so Django serves them.
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
]
