
from django import forms

from .models import User


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["user", "bio", "agreement_accepted", "avatar"]
