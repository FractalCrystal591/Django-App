from django.contrib.auth.models import User
from django.core.management import BaseCommand

from shopapp.models import Product


class Command(BaseCommand):
    def handle(self, *args, **options):
        self.stdout.write("Start demo select fields")

        user_info = User.objects.values_list("username", flat=True)
        print(user_info)
        for user_info in user_info:
            print(user_info)

        products_value = Product.objects.values("pk", "name")

        for p_value in products_value:
            print(p_value)

        self.stdout.write(f"Done")
