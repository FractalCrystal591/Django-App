"""
В этом модуле лежат различные наборы представлений.

Разные View интернет-магазина: по товарам, заказам и т.д.
"""

import logging

from timeit import default_timer
from csv import DictWriter

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group, User
from django.contrib.syndication.views import Feed
from django.urls import reverse_lazy
from django.core.cache import cache
from django.utils.decorators import method_decorator
from django.http import HttpResponse, HttpRequest, HttpResponseRedirect, JsonResponse
from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.views.generic import (TemplateView, ListView, DetailView, CreateView,
                                  UpdateView, DeleteView)
from django.views import View
from django.views.decorators.cache import cache_page
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response

from drf_spectacular.utils import extend_schema, OpenApiResponse

from .forms import ProductForm, OrderForm, GroupForm
from .models import Product, Order, ProductImage
from .common import save_csv_products
from .serializors import ProductSerializer, OrderSerializer

log = logging.getLogger(__name__)


class LatestProductFeed(Feed):
    title = "Latest Products"
    description = "Updates on changes and addition products"
    link = reverse_lazy("shopapp:products_list")

    def items(self):
        return (
            Product.objects
            .filter(archived=False, created_at__isnull=False)
            .order_by("-created_at")[:5]
        )

    def item_title(self, item: Product):
        return item.name

    def item_description(self, item: Product):
        return item.description[:100]

    def item_link(self, item: Product):
        return reverse("shopapp:product_details", kwargs={"pk": item.pk})


@extend_schema(description="Product views CRUD")
class ProductViewSet(ModelViewSet):
    """
    Набор представлений для действий над Product,
    Полный CRUD сущностей товара
    """

    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    filter_backends = [
        SearchFilter,
        DjangoFilterBackend,
        OrderingFilter,
    ]

    search_fields = ["name", "description"]

    filterset_fields = [
        "name",
        "description",
        "price",
        "discount",
        "created_at",
        "archived",
    ]
    ordering_fields = [
        "name",
        "price",
        "discount",
    ]

    @method_decorator(cache_page(60 * 2))
    def list(self, *args, **kwargs):
        # print("Hello products list")
        return super().list(*args, **kwargs)

    @extend_schema(
        summary="Get product by ID",
        description="Retrieves **product**, returns 404 if not found",
        responses={
            200: ProductSerializer,
            404: OpenApiResponse(description="Empty response, product by id not found"),
        }
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(*args, **kwargs)

    @action(methods=["get"], detail=False)
    def csv_download(self, request: Request):

        response = HttpResponse(content_type="text/csv")
        filename = "products-export.csv"
        response['Content-Disposition'] = f"attachment: filename={filename}"
        queryset = self.filter_queryset(self.get_queryset())
        fields = [
            "name",
            "description",
            "price",
            "discount",
        ]
        queryset = queryset.only(*fields)
        writer = DictWriter(response, fieldnames=fields)
        writer.writeheader()

        for product in queryset:
            writer.writerow({
                field: getattr(product, field)
                for field in fields
            })

        return response

    @action(
        detail=False,
        methods=["post"],
        parser_classes=[MultiPartParser]
    )
    def upload_csv(self, request: Request):
        products = save_csv_products(
            request.FILES["file"],
            encoding=request.encoding,
        )

        serializer = self.get_serializer(products, many=True)

        return Response(serializer.data)


class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    filter_backends = [
        SearchFilter,
        DjangoFilterBackend,
        OrderingFilter,
    ]

    searching_fields = ["user", "products"]

    filterset_fields = [
        "delivery_address",
        "promocode",
        "created_at",
        "user",
        "products",
    ]

    ordering_fields = [
        "user",
        "products",
    ]


class ShopIndexView(View):

    # @method_decorator(cache_page(60 * 2))
    def get(self, request: HttpRequest) -> HttpResponse:
        products = [
            ('Laptop', 1999),
            ('Desktop', 2999),
            ('Smartphone', 999)
        ]

        context = {
            "time_running": default_timer,
            "products": products,
            "items": 9,
        }

        log.debug("Products for shop index: %s", products)
        log.info("rendering shop index")

        print("shop index context", context)

        return render(request, 'shopapp/shop-index.html', context=context)


class GroupsListView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        context = {
            "form": GroupForm(),
            "groups": Group.objects.prefetch_related('permissions').all()
        }

        return render(request, 'shopapp/groups-list.html', context=context)

    def post(self, request: HttpRequest) -> HttpResponse:
        form = GroupForm(request.POST)

        if form.is_valid():
            form.save()

        return redirect(request.path)


class ProductDetailsView(DetailView):
    template_name = 'shopapp/product-details.html'
    # model = Product
    queryset = Product.objects.prefetch_related("images")
    context_object_name = 'product'


class ProductListView(ListView):
    template_name = 'shopapp/products_list.html'
    # model = Product
    context_object_name = 'products'
    queryset = Product.objects.filter(archived=False)


class ProductCreateView(PermissionRequiredMixin, LoginRequiredMixin, CreateView):
    permission_required = "shopapp.create_product"
    model = Product
    # fields = "name", "price", "description", "discount", "created_by", "preview"
    success_url = reverse_lazy("shopapp:products_list")
    form_class = ProductForm

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class ProductUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = "shopapp.change_product"
    model = Product
    # fields = "name", "price", "description", "discount", "preview"
    template_name_suffix = "_update_form"
    form_class = ProductForm

    def get_success_url(self):
        return reverse(
            "shopapp:product_details",
            kwargs={"pk": self.object.pk}
        )

    def form_valid(self, form):
        response = super().form_valid(form)

        images = form.files.getlist("images")

        for image in images:
            ProductImage.objects.create(
                product=self.object,
                image=image,
            )

        return response


class ProductDeleteView(PermissionRequiredMixin, DeleteView):
    permission_required = "shopapp.delete_product"
    model = Product
    success_url = reverse_lazy("shopapp:products_list")

    def form_valid(self, form):
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)


class OrdersListView(LoginRequiredMixin, ListView):
    queryset = (
        Order.objects.
        select_related("user").
        prefetch_related("products")
        .all()
    )


class OrderDetailsView(PermissionRequiredMixin, DetailView):
    permission_required = "view_order"

    queryset = (
        Order.objects.
        select_related("user").
        prefetch_related("products")
    )

    # def get(self, request: HttpRequest, *args, **kwargs) -> JsonResponse:
    #     order = self.get_object()
    #
    #     order_data = {
    #         "order_id": order.pk,
    #         "delivery_address": order.delivery_address,
    #         "promocode": order.promocode,
    #         "created_at": order.created_at,
    #         "user": str(order.user),
    #         "products": [product for product in order.products.all()]
    #     }
    #
    #     return JsonResponse({"Order": order_data})
    #
    # def get_context_data(self, **kwargs):
    #     return {}


class OrderCreateView(PermissionRequiredMixin, CreateView):
    permission_required = "create_order"

    model = Order
    fields = "__all__"
    success_url = reverse_lazy("shopapp:orders_list")


class OrderUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = "update_order"

    model = Order
    fields = "__all__"
    template_name_suffix = "_update_form"
    success_url = reverse_lazy("shopapp:orders_list")

    # def get_success_url(self):
    #     return reverse(
    #         "shopapp:orders_list",
    #         kwargs={"pk": self.object.pk}
    #     )


class OrderDeleteView(DeleteView):
    model = Order
    success_url = reverse_lazy("shopapp:orders_list")


class ProductDataExportView(View):
    def get(self, request: HttpRequest) -> JsonResponse:
        products = Product.objects.order_by("pk").all()

        products_data = [
            {
                "pk": product.pk,
                "name": product.name,
                "price": product.price,
                "archived": product.archived,
            }
            for product in products
        ]

        return JsonResponse({"products": products_data})


class UserOrdersListView(LoginRequiredMixin, ListView):
    model = Order
    owner = None
    template_name = "shopapp/user_orders_list.html"

    def get_queryset(self):
        owner: User = get_object_or_404(User, pk=self.kwargs["pk"])
        queryset = super().get_queryset()

        self.owner = owner

        queryset = (
            queryset
            .select_related("user")
            .prefetch_related("products")
            .order_by("pk")
            .filter(user_id=owner.pk)
            .all()
        )

        return queryset

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        context.update(owner=self.owner)

        return context


class UserOrdersDataExportView(View):
    def get(self, request: HttpRequest) -> JsonResponse:

        current_user = User.objects.filter(pk=self.kwargs["pk"])

        orders = Order.objects.order_by("pk")

        orders_data = [
            {
                "pk": order.pk,
                "delivery_address": order.delivery_address,
                "promocode": order.promocode,
                "created_at": order.created_at,
                "products": order.products,
                "receipt": order.receipt,
            }
            for order in orders
        ]

        return JsonResponse({"orderss": orders_data})
