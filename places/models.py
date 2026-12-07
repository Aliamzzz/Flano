from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse


class Category(models.Model):
    title = models.CharField("عنوان", max_length=80, unique=True)
    slug = models.SlugField("شناسهٔ نشانی", max_length=90, unique=True)
    description = models.CharField("توضیح کوتاه", max_length=180, blank=True)
    image = models.ImageField("تصویر دسته", upload_to="categories/", blank=True)
    is_active = models.BooleanField("فعال", default=True)
    order = models.PositiveSmallIntegerField("ترتیب نمایش", default=0)

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "دسته"
        verbose_name_plural = "دسته‌ها"

    def __str__(self):
        return self.title


class Feature(models.Model):
    title = models.CharField("عنوان ویژگی", max_length=80, unique=True)
    slug = models.SlugField("شناسهٔ نشانی", max_length=90, unique=True)

    class Meta:
        ordering = ["title"]
        verbose_name = "ویژگی"
        verbose_name_plural = "ویژگی‌ها"

    def __str__(self):
        return self.title


class Place(models.Model):
    class Parking(models.TextChoices):
        UNKNOWN = "unknown", "ثبت نشده"
        AVAILABLE = "available", "دارد"
        NEARBY = "nearby", "پارکینگ عمومی نزدیک"
        NONE = "none", "ندارد"

    name = models.CharField("نام", max_length=160)
    slug = models.SlugField("شناسهٔ نشانی", max_length=180, unique=True)
    category = models.ForeignKey(Category, verbose_name="دسته", on_delete=models.PROTECT, related_name="places")
    neighborhood = models.CharField("محله", max_length=100, blank=True)
    address = models.CharField("نشانی", max_length=240, blank=True)
    description = models.TextField("توضیحات", blank=True)
    hours = models.CharField("ساعت فعالیت", max_length=160, blank=True)
    visit_info = models.TextField("اطلاعات مراجعه", blank=True)
    parking = models.CharField("وضعیت پارکینگ", max_length=16, choices=Parking.choices, default=Parking.UNKNOWN)
    map_url = models.URLField("لینک نقشه", blank=True)
    features = models.ManyToManyField(Feature, verbose_name="ویژگی‌ها", blank=True, related_name="places")
    cover = models.ImageField("تصویر اصلی", upload_to="places/", blank=True)
    is_published = models.BooleanField("منتشر شده", default=False)
    is_sample = models.BooleanField("محتوای نمونه", default=False)
    created_at = models.DateTimeField("زمان ایجاد", auto_now_add=True)
    updated_at = models.DateTimeField("آخرین ویرایش", auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "مکان یا تجربه"
        verbose_name_plural = "مکان‌ها و تجربه‌ها"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("places:detail", kwargs={"slug": self.slug})

    @property
    def approved_reviews(self):
        return self.reviews.filter(is_approved=True)

    @property
    def average_rating(self):
        from django.db.models import Avg
        return self.approved_reviews.aggregate(value=Avg("rating"))["value"]


class PlacePhoto(models.Model):
    place = models.ForeignKey(Place, verbose_name="مکان", on_delete=models.CASCADE, related_name="photos")
    image = models.ImageField("تصویر", upload_to="places/gallery/")
    alt_text = models.CharField("متن جایگزین", max_length=180, blank=True)
    order = models.PositiveSmallIntegerField("ترتیب", default=0)

    class Meta:
        ordering = ["order", "pk"]
        verbose_name = "تصویر مکان"
        verbose_name_plural = "تصاویر مکان‌ها"

    def __str__(self):
        return f"تصویر {self.place}"


class Review(models.Model):
    place = models.ForeignKey(Place, verbose_name="مکان", on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="کاربر", on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveSmallIntegerField("امتیاز", validators=[MinValueValidator(1), MaxValueValidator(5)])
    body = models.TextField("نظر", max_length=1500)
    is_approved = models.BooleanField("تأیید شده", default=False)
    created_at = models.DateTimeField("زمان ثبت", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [models.UniqueConstraint(fields=["place", "user"], name="one_review_per_user_place")]
        verbose_name = "نظر"
        verbose_name_plural = "نظرها"

    def __str__(self):
        return f"نظر {self.user} برای {self.place}"
