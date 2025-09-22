from django import forms


class ImageUploadForm(forms.Form):
    image = forms.ImageField(required=False)
    # For webcam: base64 image string
    image_data = forms.CharField(required=False, widget=forms.HiddenInput())
