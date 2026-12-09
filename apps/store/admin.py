from django.contrib import admin

from .models import (
    Brand,
    Category,
    Comment,
    Product,
    ProductColor,
    ProductImage,
    WishList,
)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


class ProductColorInline(admin.TabularInline):
    model = ProductColor
    extra = 1
    fields = ("color", "hex_code")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "brand", "price", "stash", "is_available")
    list_select_related = ("brand", "category")
    inlines = [ProductImageInline, ProductColorInline]


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "slug")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("customer", "product", "created_at")
    list_select_related = ("customer__user", "product")
    search_fields = ("customer__user__username", "product__title", "body")


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ("product", "image", "created_at")
    list_select_related = ("product",)


@admin.register(ProductColor)
class ProductColorAdmin(admin.ModelAdmin):
    list_display = ("product", "color", "hex_code", "created_at")
    list_select_related = ("product",)


@admin.register(WishList)
class WishListAdmin(admin.ModelAdmin):
    list_display = ("customer", "product", "created_at")
    list_select_related = ("customer__user", "product")
    search_fields = ("customer__user__username", "product__title")
