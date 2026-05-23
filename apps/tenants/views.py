from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def profile_view(request, username):
    return render(
        request,
        "tenants/profile.html",
        {"profile_user": request.user},
    )
