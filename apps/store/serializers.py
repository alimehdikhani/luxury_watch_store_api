from rest_framework import serializers

from apps.users.models import Customer

from .models import Brand, Category, Comment, Product, ProductColor, ProductImage


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ["name"]


class CategorySerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="title", read_only=True)

    class Meta:
        model = Category
        fields = ["name"]


class ProductListSerializer(serializers.ModelSerializer):
    brand = BrandSerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "title",
            "slug",
            "price",
            "brand",
            "category",
            "is_available",
            "stash",
        ]


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ["image"]


class ProductColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductColor
        fields = ["color", "hex_code"]


class CommentSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(
        source="customer.user.username", read_only=True
    )

    class Meta:
        model = Comment
        fields = ["id", "customer_name", "body", "created_at"]


class ProductDetailSerializer(serializers.ModelSerializer):
    brand = BrandSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    colors = ProductColorSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = "__all__"


class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"
        read_only_fields = ["slug", "click_count", "created_at", "updated_at"]

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value


class LuxurySpecialProductSerializer(serializers.ModelSerializer):
    gender = serializers.CharField(source="get_gender_display", read_only=True)
    strap_material = serializers.CharField(
        source="get_strap_material_display", read_only=True
    )
    engine = serializers.CharField(source="get_engine_display", read_only=True)

    class Meta:
        model = Product
        fields = ["title", "price", "gender", "strap_material", "engine"]


class WishlistProductSerializer(serializers.ModelSerializer):
    main_image = serializers.ImageField(read_only=True)

    class Meta:
        model = Product
        fields = ["title", "slug", "price", "stash", "main_image"]


class WishlistCustomerSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = Customer
        fields = ["username", "email", "phone_number"]
