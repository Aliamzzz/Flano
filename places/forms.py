from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["rating", "body"]
        widgets = {
            "rating": forms.Select(choices=[(n, f"{n} از ۵") for n in range(5, 0, -1)]),
            "body": forms.Textarea(attrs={"rows": 4, "placeholder": "تجربه‌ات را با احترام بنویس…"}),
        }
