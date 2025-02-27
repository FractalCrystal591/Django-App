
from django.contrib.sitemaps.views import sitemap

from .models import Article


class BlogSitemap(sitemap):
    changefreg = "never"
    priority = 0.5

    def items(self):
        return Article.objects.filter(pub_date__isnull=False).order_by("-pub_date")

    def lastmod(self, obj: Article):
        return obj.pub_date
