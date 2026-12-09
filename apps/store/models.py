from django.core.validators import RegexValidator
from django.db import models
from django.utils.text import slugify


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SluggedMixinModel(models.Model):
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.slug:
            source = getattr(self, "title", None) or getattr(self, "name", None)
            if source:
                base_slug = slugify(source)
                slug = base_slug
                counter = 1
                queryset = type(self).objects.exclude(pk=self.pk)
                while queryset.filter(slug=slug).exists():
                    counter += 1
                    slug = f"{base_slug}-{counter}"
                self.slug = slug
        super().save(*args, **kwargs)


class Brand(BaseModel):
    name = models.CharField(max_length=100)
    meta_title = models.CharField(max_length=150)
    meta_description = models.TextField()

    def __str__(self):
        return self.name


class Category(BaseModel, SluggedMixinModel):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Product(BaseModel, SluggedMixinModel):
    GENDER_CHOICES = [("M", "Men"), ("W", "Women"), ("U", "Unisex")]
    ORIGIN_CHOICES = [("CH", "Swiss"), ("JP", "Japanese"), ("DE", "German")]
    STRAP_CHOICES = [("L", "Leather"), ("S", "Steel"), ("R", "Rubber")]
    USAGE_CHOICES = [("D", "Daily"), ("S", "Sport"), ("C", "Classic")]
    DESIGN_CHOICES = [("M", "Modern"), ("V", "Vintage"), ("C", "Classic")]
    ENGINE_CHOICES = [("Q", "Quartz"), ("A", "Automatic"), ("M", "Mechanical")]

    title = models.CharField(max_length=200)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="products")
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="products"
    )

    price = models.DecimalField(max_digits=12, decimal_places=2)
    is_discount = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)
    is_special = models.BooleanField(default=False)

    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    origin = models.CharField(max_length=2, choices=ORIGIN_CHOICES)
    strap_material = models.CharField(max_length=1, choices=STRAP_CHOICES)
    usage = models.CharField(max_length=1, choices=USAGE_CHOICES)
    design = models.CharField(max_length=1, choices=DESIGN_CHOICES)
    engine = models.CharField(max_length=1, choices=ENGINE_CHOICES)

    main_image = models.ImageField(upload_to="products/", blank=True, null=True)
    features = models.JSONField(default=dict, blank=True)
    is_luxury = models.BooleanField(default=False)
    description = models.TextField()
    meta_title = models.CharField(max_length=150, blank=True)
    meta_description = models.TextField(blank=True)
    stash = models.PositiveIntegerField(default=0)
    click_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title


class ProductImage(BaseModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="products/gallery/")

    def __str__(self):
        return f"{self.product.title} image"


class ProductColor(BaseModel):
    HEX_COLOR_VALIDATOR = RegexValidator(
        regex=r"^#[0-9A-Fa-f]{6}$",
        message="Enter a valid hex color code, for example #FFFFFF.",
    )

    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="colors"
    )
    color = models.CharField(max_length=50)
    hex_code = models.CharField(max_length=7, validators=[HEX_COLOR_VALIDATOR])

    def __str__(self):
        return f"{self.color} ({self.hex_code})"


class WishList(BaseModel):
    customer = models.ForeignKey(
        "users.Customer", on_delete=models.CASCADE, related_name="wishlist_items"
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="wishlist_items"
    )

    class Meta:
        unique_together = ("customer", "product")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.customer.user.username} - {self.product.title}"


class Comment(BaseModel):
    customer = models.ForeignKey(
        "users.Customer", on_delete=models.CASCADE, related_name="comments"
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="comments"
    )
    body = models.TextField()

    def __str__(self):
        return f"{self.customer.user.username} - {self.product.title}"
