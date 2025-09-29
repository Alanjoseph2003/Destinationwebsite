from django import forms
from .models import Destination, DestinationImage

# Custom widget that allows multiple file selection
class MultiFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True   # ✅ Enable multi-upload


class DestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = ['name', 'weather', 'state', 'district', 'google_map_link', 'description']


class DestinationImageForm(forms.ModelForm):
    image = forms.ImageField(
        widget=MultiFileInput(attrs={'multiple': True}),  # ✅ Use custom widget
        required=False
    )

    class Meta:
        model = DestinationImage
        fields = ['image']
