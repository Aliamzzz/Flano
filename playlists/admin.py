from django.contrib import admin
from .models import Playlist

@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "is_public", "updated_at")
    list_filter = ("is_public", "updated_at")
    search_fields = ("title", "owner__username")
    filter_horizontal = ("places",)
