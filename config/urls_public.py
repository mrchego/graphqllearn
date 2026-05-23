from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

from django.http import HttpResponse
from django.db import connection


def home_debug(request):
    return HttpResponse(f"PUBLIC | schema={connection.schema_name}")

urlpatterns = [
    path("", home_debug),

    path(
        "about/",
        TemplateView.as_view(template_name="pages/about.html"),
        name="about",
    ),
    path("debug/", home_debug),
    path("accounts/", include("allauth.urls")),

    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += [
        path("__debug__/", include("debug_toolbar.urls")),
    ]
