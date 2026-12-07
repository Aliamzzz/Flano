from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from places.models import Place
from .forms import PlaylistForm
from .models import Playlist


@login_required
def create(request):
    form = PlaylistForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        playlist = form.save(commit=False)
        playlist.owner = request.user
        playlist.save()
        form.save_m2m()
        messages.success(request, "فهرستت ساخته شد.")
        return redirect(playlist.get_absolute_url())
    return render(request, "playlists/form.html", {"form": form, "heading": "ساخت فهرست تازه"})


@login_required
def edit(request, public_id):
    playlist = get_object_or_404(Playlist, public_id=public_id, owner=request.user)
    form = PlaylistForm(request.POST or None, instance=playlist)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تغییرها ذخیره شد.")
        return redirect(playlist.get_absolute_url())
    return render(request, "playlists/form.html", {"form": form, "heading": "ویرایش فهرست", "playlist": playlist})


def detail(request, public_id):
    playlist = get_object_or_404(Playlist.objects.prefetch_related("places__category", "places__photos"), public_id=public_id)
    is_owner = request.user.is_authenticated and playlist.owner_id == request.user.id
    if not playlist.is_public and not is_owner:
        from django.http import Http404
        raise Http404
    return render(request, "playlists/detail.html", {"playlist": playlist, "is_owner": is_owner})


@login_required
@require_POST
def add_place(request, public_id):
    playlist = get_object_or_404(Playlist, public_id=public_id, owner=request.user)
    place = get_object_or_404(Place, pk=request.POST.get("place_id"), is_published=True)
    playlist.places.add(place)
    messages.success(request, "به فهرست اضافه شد.")
    next_url = request.POST.get("next", "")
    if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        next_url = place.get_absolute_url()
    return redirect(next_url)


@login_required
@require_POST
def remove_place(request, public_id, place_id):
    playlist = get_object_or_404(Playlist, public_id=public_id, owner=request.user)
    playlist.places.remove(get_object_or_404(Place, pk=place_id))
    return redirect(playlist.get_absolute_url())


@login_required
@require_POST
def delete(request, public_id):
    playlist = get_object_or_404(Playlist, public_id=public_id, owner=request.user)
    playlist.delete()
    messages.success(request, "فهرست حذف شد.")
    return redirect("accounts:profile")
