from django.urls import reverse_lazy, reverse
from django.shortcuts import redirect
from django.contrib.syndication.views import Feed
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Article, Author, Category, Tag
from .forms import ArticleForm, AuthorForm, CategoryForm, TagForm


class ArticlesListView(ListView):
    template_name = "blogapp/articles_list.html"
    context_object_name = "articles"
    queryset = (Article.objects
                .filter(pub_date__isnull=False)
                .order_by("-pub_date")
                .select_related("author"))


class ArticlesDetailsView(DetailView):
    model = Article
    template_name = "blogapp/article_details.html"
    queryset = Article.objects.all()


class ArticleCreateView(CreateView):
    template_name = "blogapp/article_create.html"
    model = Article
    form_class = ArticleForm
    success_url = reverse_lazy("blogapp:articles_list")


class ArticleUpdateView(UpdateView):
    template_name = "blogapp/article_update.html"
    model = Article
    form_class = ArticleForm
    success_url = reverse_lazy("blogapp:articles_list")


class ArticleDeleteView(DeleteView):
    template_name = "blogapp/article_delete.html"
    model = Article
    form_class = ArticleForm
    success_url = reverse_lazy("blogapp:articles_list")


class LatestArticlesView(Feed):
    title = "Blog Articles (latest)"
    description = "Updates on changes and addition blog articles"
    link = reverse_lazy("blogapp:articles_list")

    def items(self):
        return (
            Article.objects
            .filter(pub_date__isnull=False)
            .order_by("-pub_date")[:5]
        )

    def item_title(self, item: Article):
        return item.title

    def item_description(self, item: Article):
        return item.content[:200]

    def item_link(self, item: Article):
        return reverse("blogapp:article_details", kwargs={"pk": item.pk})


class AuthorListView(ListView):
    template_name = "blogapp/authors_list.html"
    context_object_name = "authors"
    queryset = Author.objects.all()


class AuthorCreateView(CreateView):
    template_name = "blogapp/author_create.html"
    model = Author
    form_class = AuthorForm
    success_url = reverse_lazy("blogapp:authors_list")


class CategoryListView(ListView):
    template_name = "blogapp/categories_list.html"
    context_object_name = "categories"
    queryset = Category.objects.all()


class CategoryCreateView(CreateView):
    template_name = "blogapp/category_create.html"
    model = Category
    form_class = CategoryForm
    success_url = reverse_lazy("blogapp:categories_list")


class TagListView(ListView):
    template_name = "blogapp/tags_list.html"
    context_object_name = "tags"
    queryset = Tag.objects.all()


class TagCreateView(CreateView):
    template_name = "blogapp/tag_create.html"
    model = Tag
    form_class = TagForm
    success_url = reverse_lazy("blogapp:tags_list")
