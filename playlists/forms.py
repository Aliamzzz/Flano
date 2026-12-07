from django import forms
from places.models import Place
from .models import Playlist


class PlaylistForm(forms.ModelForm):
    class Meta:
        model = Playlist
        fields = ["title", "description", "is_public", "places"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "places": forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["places"].queryset = Place.objects.filter(is_published=True).select_related("category")
        self.fields["places"].required = False
