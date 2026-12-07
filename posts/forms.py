from django import forms
from .models import UserPost


class UserPostForm(forms.ModelForm):
    rating = forms.TypedChoiceField(
        label="امتیاز از ۱۰",
        choices=[("", "انتخاب امتیاز")] + [(n, f"{n} از ۱۰") for n in range(1, 11)],
        coerce=int,
        empty_value=None,
        required=False,
    )

    class Meta:
        model = UserPost
        fields = ["image", "caption", "rating"]
        widgets = {
            "image": forms.ClearableFileInput(attrs={"accept": "image/*"}),
            "caption": forms.Textarea(attrs={"rows": 5, "placeholder": "از تجربه‌ات بگو…"}),
        }

    def __init__(self, *args, target_kind, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["image"].help_text = "یک تصویر با حجم حداکثر ۸ مگابایت انتخاب کن."
        self.fields["caption"].required = False
        self.fields["caption"].help_text = "نوشتن کپشن اختیاری است."
        self.fields["rating"].required = target_kind == "place"
        if target_kind == "business":
            self.fields.pop("rating")

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image and image.size > 8 * 1024 * 1024:
            raise forms.ValidationError("حجم تصویر باید کمتر از ۸ مگابایت باشد.")
        return image
