from django.contrib import admin
from .models import Brand, Category, Product, ProductImage, ProductColor, Comment

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

class ProductColorInline(admin.TabularInline):
    model = ProductColor
    extra = 1

class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'brand', 'price', 'stash', 'is_available')
    inlines = [ProductImageInline, ProductColorInline]

admin.site.register(Brand)
admin.site.register(Category)
admin.site.register(Product, ProductAdmin)
admin.site.register(Comment)