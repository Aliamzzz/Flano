from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .forms import SignUpForm
from playlists.models import Playlist


def signup(request):
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        from django.contrib.auth import login
        login(request, user)
        return render(request, "accounts/signup_done.html")
    return render(request, "accounts/signup.html", {"form": form})


@login_required
def profile(request):
    playlists = Playlist.objects.filter(owner=request.user).prefetch_related("places")
    return render(request, "accounts/profile.html", {"playlists": playlists})
