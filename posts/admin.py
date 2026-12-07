from django.contrib import admin
from .models import PostLike, UserPost


@admin.register(UserPost)
class UserPostAdmin(admin.ModelAdmin):
    list_display = ("id", "author", "place", "business", "rating", "created_at")
    list_filter = ("created_at",)
    search_fields = ("author__username", "caption", "place__name", "business__name")
    readonly_fields = ("created_at", "updated_at")


@admin.register(PostLike)
class PostLikeAdmin(admin.ModelAdmin):
    list_display = ("post", "user", "created_at")
    search_fields = ("post__caption", "user__username")
    readonly_fields = ("created_at",)
