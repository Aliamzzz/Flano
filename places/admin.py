from django.contrib import admin
from .models import Category, Feature, Place, PlacePhoto


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "order")
    list_editable = ("is_active", "order")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}


class PlacePhotoInline(admin.TabularInline):
    model = PlacePhoto
    extra = 1


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "neighborhood", "is_published", "is_sample", "updated_at")
    list_filter = ("is_published", "is_sample", "category", "neighborhood")
    search_fields = ("name", "address", "neighborhood", "description")
    filter_horizontal = ("features",)
    prepopulated_fields = {"slug": ("name",)}
    inlines = (PlacePhotoInline,)
