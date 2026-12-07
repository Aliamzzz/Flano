from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q
from django.urls import reverse


class UserPost(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="نویسنده", on_delete=models.CASCADE, related_name="posts")
    place = models.ForeignKey("places.Place", verbose_name="تجربه", on_delete=models.CASCADE, null=True, blank=True, related_name="user_posts")
    business = models.ForeignKey("businesses.BusinessProfile", verbose_name="کسب‌وکار", on_delete=models.CASCADE, null=True, blank=True, related_name="posts")
    image = models.ImageField("تصویر", upload_to="user-posts/%Y/%m/")
    caption = models.CharField("کپشن", max_length=1400, blank=True)
    rating = models.PositiveSmallIntegerField("امتیاز تجربه از ۱۰", null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(10)])
    created_at = models.DateTimeField("زمان ثبت", auto_now_add=True)
    updated_at = models.DateTimeField("آخرین ویرایش", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=(Q(place__isnull=False, business__isnull=True) | Q(place__isnull=True, business__isnull=False)),
                name="post_has_one_target",
            ),
            models.CheckConstraint(
                condition=(Q(place__isnull=False, rating__isnull=False) | Q(business__isnull=False, rating__isnull=True)),
                name="rating_only_on_experience_post",
            ),
            models.CheckConstraint(
                condition=(Q(rating__isnull=True) | Q(rating__gte=1, rating__lte=10)),
                name="post_rating_between_one_and_ten",
            ),
        ]
        verbose_name = "پست کاربر"
        verbose_name_plural = "پست‌های کاربران"

    def __str__(self):
        target = self.place or self.business
        return f"پست {self.author} دربارهٔ {target}"

    def clean(self):
        if bool(self.place_id) == bool(self.business_id):
            from django.core.exceptions import ValidationError
            raise ValidationError("هر پست باید دقیقاً به یک تجربه یا یک کسب‌وکار وصل باشد.")
        if self.place_id and self.rating is None:
            from django.core.exceptions import ValidationError
            raise ValidationError({"rating": "برای پست تجربه ثبت امتیاز الزامی است."})
        if self.business_id and self.rating is not None:
            from django.core.exceptions import ValidationError
            raise ValidationError({"rating": "برای پست کسب‌وکار امتیاز ثبت نمی‌شود."})

    def get_absolute_url(self):
        return reverse("posts:detail", kwargs={"pk": self.pk})


class PostLike(models.Model):
    post = models.ForeignKey(UserPost, verbose_name="پست", on_delete=models.CASCADE, related_name="likes")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="کاربر", on_delete=models.CASCADE, related_name="post_likes")
    created_at = models.DateTimeField("زمان پسندیدن", auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["post", "user"], name="one_like_per_user_post")]
        verbose_name = "پسند پست"
        verbose_name_plural = "پسندهای پست"

    def __str__(self):
        return f"{self.user} پسندید: {self.post_id}"
