from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BusinessSubmissionForm
from .models import BusinessProfile
from posts.models import UserPost
from posts.querysets import with_like_state


def submit_request(request):
    form = BusinessSubmissionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        submission = form.save(commit=False)
        if request.user.is_authenticated:
            submission.user = request.user
        submission.save()
        return render(request, "businesses/submitted.html")
    return render(request, "businesses/request.html", {"form": form})


def public_profile(request, slug):
    profile = get_object_or_404(BusinessProfile, slug=slug, is_verified=True, is_public=True)
    posts = with_like_state(UserPost.objects.filter(business=profile).select_related("author"), request.user)
    return render(request, "businesses/profile.html", {"profile": profile, "user_posts": posts})
