from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

User = get_user_model()


@login_required
def detail_view(request, username):
    user = get_object_or_404(User, username=username)

    return render(
        request,
        "accounts/detail.html",
        {"profile_user": user},
    )
