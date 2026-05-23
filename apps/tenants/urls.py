from django.urls import path

from .views import profile_view

app_name = "users"

urlpatterns = [
    path("<str:username>/", profile_view, name="detail"),
]
