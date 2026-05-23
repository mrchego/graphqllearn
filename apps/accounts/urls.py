from django.urls import path
from .views import detail_view

app_name = "accounts"

urlpatterns = [
    path("<str:username>/", detail_view, name="detail"),
]
