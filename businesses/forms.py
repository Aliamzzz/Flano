from django import forms
from .models import BusinessSubmission


class BusinessSubmissionForm(forms.ModelForm):
    class Meta:
        model = BusinessSubmission
        fields = ["business_name", "request_type", "contact_name", "contact_email", "contact_phone", "details"]
        widgets = {"details": forms.Textarea(attrs={"rows": 5})}
