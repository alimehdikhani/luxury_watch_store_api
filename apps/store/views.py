from django.db.models import Avg, F, Prefetch
from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.users.models import Customer

from .models import Comment, Product, WishList
from .serializers import (
    LuxurySpecialProductSerializer,
    ProductCreateSerializer,
    ProductDetailSerializer,
    ProductListSerializer,
    WishlistCustomerSerializer,
    WishlistProductSerializer,
)


class ProductListCreateView(APIView):
    """List all products and allow creating a new product."""

    def get(self, request):
        products = Product.objects.select_related("brand", "category").all()
        serializer = ProductListSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ProductCreateSerializer(
            data=request.data, context={"request": request}
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailView(APIView):
    """Return one product with all related data and increment its click count."""

    def get(self, request, slug):
        product = get_object_or_404(
            Product.objects.select_related("brand", "category").prefetch_related(
                "images",
                "colors",
                Prefetch(
                    "comments",
                    queryset=Comment.objects.select_related("customer__user"),
                ),
            ),
            slug=slug,
        )

        Product.objects.filter(pk=product.pk).update(
            click_count=F("click_count") + 1
        )
        product.click_count += 1

        serializer = ProductDetailSerializer(
            product, context={"request": request}
        )
        return Response(serializer.data, status=status.HTTP_200_OK)


class LuxurySpecialView(APIView):
    """List luxury special products and the average luxury product price."""

    def get(self, request):
        products = Product.objects.filter(
            is_special=True,
            is_luxury=True,
            is_available=True,
        )
        average_price = Product.objects.filter(is_luxury=True).aggregate(
            Avg("price")
        )["price__avg"]

        serializer = LuxurySpecialProductSerializer(products, many=True)
        return Response(
            {
                "average_luxury_price": (
                    average_price if average_price is not None else 0
                ),
                "products": serializer.data,
            },
            status=status.HTTP_200_OK,
        )


class WishlistView(APIView):
    """Return the authenticated customer's profile and wishlist products."""

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        customer = get_object_or_404(
            Customer.objects.select_related("user"), user=request.user
        )
        wishlist_items = (
            WishList.objects.filter(customer=customer)
            .select_related("product__brand", "product__category")
            .order_by("-created_at")
        )
        products = [item.product for item in wishlist_items]

        product_serializer = WishlistProductSerializer(
            products, many=True, context={"request": request}
        )
        customer_serializer = WishlistCustomerSerializer(customer)

        return Response(
            {
                "customer": customer_serializer.data,
                "wishlist": product_serializer.data,
            },
            status=status.HTTP_200_OK,
        )
