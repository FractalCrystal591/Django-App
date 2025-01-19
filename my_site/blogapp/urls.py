from django.urls import path

from .views import (
    ArticlesListView,
    ArticleCreateView,
    AuthorListView,
    AuthorCreateView,
    CategoryListView,
    CategoryCreateView,
    TagListView,
    TagCreateView,
)

app_name = "blogapp"

urlpatterns = [

    path("articles/", ArticlesListView.as_view(), name="articles_list"),
    path("articles/create/", ArticleCreateView.as_view(), name="article_create"),

    path("authors/", AuthorListView.as_view(), name="authors_list"),
    path("authors/create/", AuthorCreateView.as_view(), name="author_create"),

    path("categories/", CategoryListView.as_view(), name="categories_list"),
    path("categories/create/", CategoryCreateView.as_view(), name="category_create"),

    path("tags/", TagListView.as_view(), name="tags_list"),
    path("tags/create/", TagCreateView.as_view(), name="tag_create"),

]
