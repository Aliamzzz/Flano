from django.db.models import BooleanField, Count, Exists, OuterRef, Value
from .models import PostLike


def with_like_state(queryset, user):
    queryset = queryset.annotate(like_count=Count("likes", distinct=True))
    if user.is_authenticated:
        return queryset.annotate(viewer_liked=Exists(PostLike.objects.filter(post_id=OuterRef("pk"), user_id=user.pk)))
    return queryset.annotate(viewer_liked=Value(False, output_field=BooleanField()))
