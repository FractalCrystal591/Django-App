
from django.contrib.sitemaps import Sitemap

from .models import Product


class ShopappSitemap(Sitemap):
    changefreg = "never"
    priority = 0.5

    def items(self):
        return Product.objects.all().order_by("-created_at")

    def last_mod(self):
        return Product.created_at
