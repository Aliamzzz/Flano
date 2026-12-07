from django.conf import settings
from django.db import models
from django.urls import reverse


class BusinessProfile(models.Model):
    """Owner-supplied details stay private until a staff member verifies them."""
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="حساب مالک", on_delete=models.CASCADE, related_name="business_profiles")
    name = models.CharField("نام کسب‌وکار", max_length=160)
    slug = models.SlugField("شناسهٔ نشانی", max_length=180, unique=True, blank=True, null=True)
    description = models.TextField("معرفی", blank=True)
    contact_name = models.CharField("نام رابط", max_length=120, blank=True)
    contact_email = models.EmailField("ایمیل رابط", blank=True)
    contact_phone = models.CharField("شماره تماس رابط", max_length=40, blank=True)
    is_verified = models.BooleanField("تأیید هویت", default=False)
    is_public = models.BooleanField("پروفایل عمومی", default=False)
    created_at = models.DateTimeField("زمان ثبت", auto_now_add=True)

    class Meta:
        verbose_name = "پروفایل کسب‌وکار"
        verbose_name_plural = "پروفایل‌های کسب‌وکار"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("businesses:profile", kwargs={"slug": self.slug})


class BusinessSubmission(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "در انتظار بررسی"
        REVIEWING = "reviewing", "در حال بررسی"
        APPROVED = "approved", "تأیید شده"
        REJECTED = "rejected", "نیازمند پیگیری"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="حساب ثبت‌کننده", on_delete=models.SET_NULL, null=True, blank=True, related_name="business_submissions")
    business_name = models.CharField("نام کسب‌وکار", max_length=160)
    request_type = models.CharField("نوع درخواست", max_length=20, choices=[("new", "ثبت کسب‌وکار"), ("update", "اصلاح اطلاعات")], default="new")
    contact_name = models.CharField("نام رابط", max_length=120)
    contact_email = models.EmailField("ایمیل رابط")
    contact_phone = models.CharField("شماره تماس رابط", max_length=40, blank=True)
    details = models.TextField("اطلاعات و توضیحات", help_text="نشانی، محله، ساعت فعالیت یا اصلاح موردنظر را بنویسید.")
    status = models.CharField("وضعیت", max_length=16, choices=Status.choices, default=Status.PENDING)
    staff_notes = models.TextField("یادداشت مدیر", blank=True)
    created_at = models.DateTimeField("زمان ثبت", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "درخواست کسب‌وکار"
        verbose_name_plural = "درخواست‌های کسب‌وکار"

    def __str__(self):
        return f"{self.business_name} — {self.get_status_display()}"
