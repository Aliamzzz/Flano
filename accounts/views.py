from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from businesses.models import BusinessProfile
from posts.models import UserPost
from posts.querysets import with_like_state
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
    posts = with_like_state(UserPost.objects.filter(author=request.user).select_related("place", "business"), request.user)
    return render(request, "accounts/profile.html", {"playlists": playlists, "user_posts": posts})


def public_profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    playlists = Playlist.objects.filter(owner=profile_user, is_public=True).prefetch_related("places")
    visible_targets = Q(place__is_published=True) | Q(business__is_verified=True, business__is_public=True)
    user_posts = with_like_state(
        UserPost.objects.filter(author=profile_user).filter(visible_targets).select_related("place", "business"),
        request.user,
    )
    return render(request, "accounts/public_profile.html", {"profile_user": profile_user, "playlists": playlists, "user_posts": user_posts})
