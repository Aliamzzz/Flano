from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import ReviewForm
from .models import Category, Feature, Place, Review


def discover(request):
    places = Place.objects.filter(is_published=True).select_related("category").prefetch_related("features", "photos")
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    neighborhood = request.GET.get("neighborhood", "").strip()
    feature = request.GET.get("feature", "")
    sort = request.GET.get("sort", "name")
    if query:
        places = places.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(neighborhood__icontains=query))
    if category:
        places = places.filter(category__slug=category)
    if neighborhood:
        places = places.filter(neighborhood__icontains=neighborhood)
    if feature:
        places = places.filter(features__slug=feature)
    if sort == "recent":
        places = places.order_by("-updated_at", "name")
    else:
        sort = "name"
        places = places.order_by("name")
    neighborhoods = Place.objects.filter(is_published=True).exclude(neighborhood="").values_list("neighborhood", flat=True).distinct().order_by("neighborhood")
    page = Paginator(places.distinct(), 9).get_page(request.GET.get("page"))
    return render(request, "places/discover.html", {
        "page_obj": page, "categories": Category.objects.filter(is_active=True), "features": Feature.objects.all(),
        "neighborhoods": neighborhoods, "query": query, "selected_category": category,
        "selected_neighborhood": neighborhood, "selected_feature": feature, "selected_sort": sort,
    })


def detail(request, slug):
    place = get_object_or_404(Place.objects.select_related("category").prefetch_related("features", "photos"), slug=slug, is_published=True)
    form = ReviewForm()
    user_playlists = request.user.playlists.all() if request.user.is_authenticated else []
    return render(request, "places/detail.html", {"place": place, "review_form": form, "user_playlists": user_playlists})


@login_required
@require_POST
def add_review(request, slug):
    place = get_object_or_404(Place, slug=slug, is_published=True)
    form = ReviewForm(request.POST)
    if Review.objects.filter(place=place, user=request.user).exists():
        messages.info(request, "برای این تجربه قبلاً نظر ثبت کرده‌ای.")
    elif form.is_valid():
        review = form.save(commit=False)
        review.place = place
        review.user = request.user
        review.save()
        messages.success(request, "نظر تو پس از بررسی مدیر نمایش داده می‌شود.")
    else:
        messages.error(request, "لطفاً امتیاز و متن نظر را بررسی کن.")
    return redirect(place.get_absolute_url())
