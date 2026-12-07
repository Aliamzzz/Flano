from django.contrib import admin
from .models import BusinessProfile, BusinessSubmission

@admin.register(BusinessProfile)
class BusinessProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "is_verified", "is_public")
    list_filter = ("is_verified", "is_public")
    search_fields = ("name", "owner__username", "contact_email", "contact_phone")
    prepopulated_fields = {"slug": ("name",)}

@admin.register(BusinessSubmission)
class BusinessSubmissionAdmin(admin.ModelAdmin):
    list_display = ("business_name", "request_type", "status", "created_at")
    list_filter = ("status", "request_type", "created_at")
    search_fields = ("business_name", "contact_name", "contact_email", "contact_phone", "details")
    readonly_fields = ("created_at",)
