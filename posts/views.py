from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from businesses.models import BusinessProfile
from places.models import Place
from .forms import UserPostForm
from .models import PostLike, UserPost
from .querysets import with_like_state


@login_required
def create_for_place(request, slug):
    place = get_object_or_404(Place, slug=slug, is_published=True)
    instance = UserPost(author=request.user, place=place)
    form = UserPostForm(request.POST or None, request.FILES or None, target_kind="place", instance=instance)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.place = place
        post.save()
        messages.success(request, "پستت منتشر شد.")
        return redirect(post.get_absolute_url())
    return render(request, "posts/form.html", {"form": form, "target": place, "target_kind": "place"})


@login_required
def create_for_business(request, slug):
    business = get_object_or_404(BusinessProfile, slug=slug, is_verified=True, is_public=True)
    instance = UserPost(author=request.user, business=business)
    form = UserPostForm(request.POST or None, request.FILES or None, target_kind="business", instance=instance)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.business = business
        post.save()
        messages.success(request, "پستت منتشر شد.")
        return redirect(post.get_absolute_url())
    return render(request, "posts/form.html", {"form": form, "target": business, "target_kind": "business"})


def detail(request, pk):
    post = get_object_or_404(with_like_state(UserPost.objects.select_related("author", "place", "business"), request.user), pk=pk)
    if post.place_id and not post.place.is_published:
        raise Http404
    if post.business_id and not (post.business.is_verified and post.business.is_public):
        raise Http404
    is_author = request.user.is_authenticated and post.author_id == request.user.id
    return render(request, "posts/detail.html", {"post": post, "is_author": is_author, "share_url": request.build_absolute_uri(post.get_absolute_url())})


@login_required
@require_POST
def toggle_like(request, pk):
    visible_targets = Q(place__is_published=True) | Q(business__is_verified=True, business__is_public=True)
    post = get_object_or_404(UserPost.objects.filter(visible_targets), pk=pk)
    like, created = PostLike.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
    next_url = request.POST.get("next", "")
    if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        next_url = post.get_absolute_url()
    return redirect(next_url)


@login_required
@require_POST
def delete(request, pk):
    post = get_object_or_404(UserPost, pk=pk)
    if post.author_id != request.user.id:
        raise PermissionDenied
    post.delete()
    messages.success(request, "پست حذف شد.")
    return redirect("accounts:profile")
