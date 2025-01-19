from django import forms

from .models import Article, Author, Category, Tag


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = [
            "title",
            "content",
            "author",
            "category",
            "tag",
        ]


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = [
            "name",
            "bio",
        ]


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = [
            "name",
        ]


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = [
            "name",
        ]
