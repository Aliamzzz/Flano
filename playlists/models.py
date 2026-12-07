import uuid
from django.conf import settings
from django.db import models
from django.urls import reverse


class Playlist(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="سازنده", on_delete=models.CASCADE, related_name="playlists")
    public_id = models.UUIDField("شناسهٔ اشتراک", default=uuid.uuid4, unique=True, editable=False)
    title = models.CharField("عنوان فهرست", max_length=100)
    description = models.TextField("توضیح", blank=True, max_length=600)
    places = models.ManyToManyField("places.Place", verbose_name="مکان‌ها", blank=True, related_name="playlists")
    is_public = models.BooleanField("قابل مشاهده با لینک", default=False)
    created_at = models.DateTimeField("زمان ایجاد", auto_now_add=True)
    updated_at = models.DateTimeField("آخرین ویرایش", auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        verbose_name = "فهرست شخصی"
        verbose_name_plural = "فهرست‌های شخصی"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("playlists:detail", kwargs={"public_id": self.public_id})
