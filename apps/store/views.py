from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.shortcuts import get_object_or_404
from django.db.models import F, Avg

from .models import Product
from .serializers import (
    ProductListSerializer, 
    ProductDetailSerializer, 
    ProductCreateSerializer
)

# 1. API: Ürün Listesi ve Yeni Ürün Ekleme
class ProductListCreateView(APIView):
    def get(self, request):
        # OPTİMİZASYON: N+1 problemini çözmek için select_related kullanıyoruz
        products = Product.objects.select_related('brand', 'category').all()
        serializer = ProductListSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ProductCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 2. API: Ürün Detayı (Click count artırma ve Tüm İlişkiler)
class ProductDetailView(APIView):
    def get(self, request, slug):
        # OPTİMİZASYON: Tüm ilişkili tabloları (resimler, renkler, yorumlar) tek sorguda çekiyoruz
        product = get_object_or_404(
            Product.objects.select_related('brand', 'category')
            .prefetch_related('images', 'colors', 'comments__customer'), 
            slug=slug
        )
        
        # OPTİMİZASYON: Click_count'u F() ifadesi ile atomik olarak 1 artırıyoruz.
        # Bu yöntem, eşzamanlı isteklerde veri kaybını önler ve optimize çalışır.
        Product.objects.filter(id=product.id).update(click_count=F('click_count') + 1)
        product.refresh_from_db()

        serializer = ProductDetailSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)

# 3. API: Lüks ve Özel Ürünler + Ortalama Fiyat
class LuxurySpecialView(APIView):
    def get(self, request):
        products = Product.objects.filter(
            is_special=True, 
            is_luxury=True, 
            is_available=True
        ).select_related('brand')
        
        # OPTİMİZASYON: Lüks ürünlerin ortalama fiyatını veritabanı seviyesinde (Aggregate) hesaplıyoruz
        avg_price = Product.objects.filter(is_luxury=True).aggregate(Avg('price'))['price__avg']
        
        data = [
            {
                "title": p.title,
                "price": p.price,
                "gender": p.get_gender_display(),
                "strap_material": p.get_strap_material_display(),
            } for p in products
        ]
        
        return Response({
            "average_luxury_price": avg_price if avg_price else 0,
            "products": data
        }, status=status.HTTP_200_OK)

# 4. API: Kullanıcı İstek Listesi (Wishlist)
class WishlistView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        customer = request.user
        # İlişkili ürünleri çekerken N+1'e düşmemek için select_related kullanıyoruz
        wishlist_items = customer.wishlist.select_related('brand', 'category').all()
        
        serializer = ProductListSerializer(wishlist_items, many=True)
        
        user_info = {
            "username": customer.username,
            "email": customer.email,
            "phone_number": customer.phone_number
        }

        return Response({
            "customer": user_info,
            "wishlist": serializer.data
        }, status=status.HTTP_200_OK)