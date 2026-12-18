from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Enquiry, Property

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ("name", "email", "phone", "message")
        widgets = {"message": forms.Textarea(attrs={"rows": 4})}

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = (
            "title", "slug", "property_type", "listing_type", "price",
            "city", "locality", "address", "bedrooms", "bathrooms",
            "area_sqft", "description", "image", "is_featured", "is_published"
        )
