from django.urls import path
from .views import ProductListCreateView, ProductDetailView, LuxurySpecialView, WishlistView

urlpatterns = [
    path('products/', ProductListCreateView.as_view(), name='product-list'),
    path('products/<slug:slug>/', ProductDetailView.as_view(), name='product-detail'),
    path('luxury-special/', LuxurySpecialView.as_view(), name='luxury-special'),
    path('me/wishlist/', WishlistView.as_view(), name='wishlist'),
]