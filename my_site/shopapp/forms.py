from django.contrib.auth.models import Group
from django import forms

from .models import Product, Order


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ["name"]


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "price", "description", "discount", "created_by", "preview"]

    images = forms.ImageField(
        widget=forms.ClearableFileInput(attrs={"multiple": ""}),
        required=False
    )


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = "__all__"


class CSVImportForm(forms.Form):
    csv_file = forms.FileField()
