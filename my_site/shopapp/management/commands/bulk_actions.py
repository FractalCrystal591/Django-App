from django.contrib.auth.models import User
from django.core.management import BaseCommand

from shopapp.models import Product


class Command(BaseCommand):
    def handle(self, *args, **options):
        self.stdout.write("Creating order with products")

        result = Product.objects.filter(
            name__contains="Smartphone"
        ).update(discount=10)

        print(result)

        # u_info = User.objects.only("username").all()
        # info = []
        # price = 0
        # m = 0
        # for i in u_info:
        #     m += 1
        #     price += 199
        #     info.append((f"Smartphone {m}", price, i))
        #
        # products = [
        #     Product(name=name, price=price, created_by=created_by)
        #     for name, price, created_by in info
        # ]
        #
        # result = Product.objects.bulk_create(products)
        #
        # for obj in result:
        #     print(obj)

        self.stdout.write(f"Created order")
