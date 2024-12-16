from string import ascii_letters
from random import choices

from django.contrib.auth.models import User
from django.conf import settings
from django.urls import reverse
from django.test import TestCase

from .models import Product, Order

from .utils import add_two_numbers


class AddTwoNumbersTestCase(TestCase):
    def test_add_two_numbers(self):
        result = add_two_numbers(2, 3)
        self.assertEqual(result, 5)


class ProductCreateViewTestCase(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.user = User.objects.create_user(username="admin", password="123")
        cls.user.is_staff = True
        cls.user.is_superuser = True
        cls.user.save()

        cls.product_name = "".join(choices(ascii_letters, k=10))

        Product.objects.filter(name=cls.product_name).delete()

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()

    def test_create_product(self):

        self.client.login(username="admin", password="123")

        response = self.client.post(
            reverse("shopapp:product_create"),
            {
                "name": self.product_name,
                "price": "2999",
                "description": "A table made with natural wood",
                "discount": "20",
                "created_by": self.user.id,
            },
            HTTP_USER_AGENT='Mozilla/5.0',
        )
        self.assertRedirects(response, reverse("shopapp:products_list"))

        self.assertTrue(Product.objects.filter(name=self.product_name).exists())


class ProductDetailsViewTestCase(TestCase):

    @classmethod
    def setUpClass(cls):
        cls.user = User.objects.create_user(username="admin", password="123")

        cls.product = Product.objects.create(name="Test Product", created_by=cls.user)

    @classmethod
    def tearDownClass(cls):
        cls.product.delete()
        cls.user.delete()

    def test_get_product(self):
        response = self.client.get(
            reverse("shopapp:product_details", kwargs={"pk": self.product.pk}),
            HTTP_USER_AGENT='Mozilla/5.0'
        )

        self.assertEqual(response.status_code, 200)

    def test_get_product_and_check_content(self):
        response = self.client.get(
            reverse("shopapp:product_details", kwargs={"pk": self.product.pk}),
            HTTP_USER_AGENT='Mozilla/5.0'
        )

        self.assertContains(response, self.product.name)


class ProductsListViewTestCase(TestCase):
    fixtures = [
        "users-fixture.json",
        "products-fixture.json",
    ]

    def test_products(self):

        response = self.client.get(reverse("shopapp:products_list"),
                                   HTTP_USER_AGENT='Mozilla/5.0')

        self.assertQuerySetEqual(
            qs=Product.objects.filter(archived=False).all(),
            values=[p.pk for p in response.context['products']],
            transform=lambda x: x.pk
        )

        self.assertTemplateUsed(response, 'shopapp/products_list.html')


class OrdersListViewTestCase(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.credentials = dict(username="Carl", password="qwerty")
        cls.user = User.objects.create_user(**cls.credentials)

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()

    def setUp(self):
        self.client.force_login(self.user)

    def test_order_view(self):
        response = self.client.get(reverse("shopapp:orders_list"),
                                   HTTP_USER_AGENT='Mozilla/5.0')

        self.assertContains(response, "Order")

    def test_order_view_and_authentication(self):
        self.client.logout()
        response = self.client.get(reverse("shopapp:orders_list"),
                                   HTTP_USER_AGENT='Mozilla/5.0')

        self.assertEqual(response.status_code, 302)
        self.assertIn(str(settings.LOGIN_URL), response.url)


class ProductsExportViewTestCase(TestCase):
    fixtures = [
        "users-fixture.json",
        "products-fixture.json"
    ]

    def test_get_products_view(self):
        response = self.client.get(reverse("shopapp:products_export"),
                                   HTTP_USER_AGENT='Mozilla/5.0')

        self.assertEqual(response.status_code, 200)

        products = Product.objects.order_by("pk").all()

        expected_data = [
            {
                "pk": product.pk,
                "name": product.name,
                "price": str(product.price),
                "archived": product.archived,
            }
                for product in products]

        products_data = response.json()

        self.assertEqual(products_data["products"], expected_data)


class OrderDetailsViewTestCase(TestCase):
    fixtures = [
        "user-fixtures.json",
        "products-fixtures.json",
        "orders-fixtures.json",
    ]

    @classmethod
    def setUpClass(cls):
        cls.credentials = dict(username="Carl", password="qwerty")
        cls.user = User.objects.create_user(**cls.credentials)
        cls.user.is_staff = True
        cls.user.is_superuser = True
        cls.user.save()

        cls.order = Order.objects.create(delivery_address="Test address",
                                         promocode="Test promocode",
                                         user=cls.user)

        product = Product.objects.first()
        cls.order.products.add(product)

    def setUp(self):
        self.client.force_login(self.user)

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()
        cls.order.delete()

    def test_order_details_view(self):
        response = self.client.get(reverse("shopapp:order_details",
                                           kwargs={"pk": self.order.pk}),
                                   HTTP_USER_AGENT="Mozilla/5.0")

        order = response.json()

        self.assertIn(order["Order"]["delivery_address"], self.order.delivery_address)

        self.assertIn(order["Order"]["promocode"], self.order.promocode)

        self.assertEqual(order["Order"]["order_id"], self.order.id)
