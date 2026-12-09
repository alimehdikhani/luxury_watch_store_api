from decimal import Decimal

from django.contrib.auth import get_user_model
from django.db import IntegrityError, connection, transaction
from django.test import TestCase
from django.test.utils import CaptureQueriesContext
from rest_framework.test import APIClient

from apps.users.models import Customer

from .models import Brand, Category, Comment, Product, ProductColor, WishList

User = get_user_model()


class StoreModelTests(TestCase):
    def test_models_match_the_required_structure(self):
        self.assertTrue(Category._meta.get_field("title"))
        self.assertTrue(Category._meta.get_field("slug"))
        self.assertTrue(ProductColor._meta.get_field("color"))
        self.assertTrue(ProductColor._meta.get_field("hex_code"))
        self.assertEqual(
            WishList._meta.unique_together, (("customer", "product"),)
        )

    def test_customer_is_a_one_to_one_profile_of_user(self):
        field = Customer._meta.get_field("user")
        self.assertTrue(field.one_to_one)
        self.assertEqual(field.related_model, User)

    def test_customer_has_timestamps(self):
        field_names = {field.name for field in Customer._meta.fields}
        self.assertIn("created_at", field_names)
        self.assertIn("updated_at", field_names)

    def test_customer_profile_is_created_automatically(self):
        user = User.objects.create_user(
            username="signal-user",
            email="signal@example.com",
            password="Test1234!",
        )
        self.assertTrue(hasattr(user, "customer"))
        self.assertEqual(user.customer.user, user)


class StoreAPITests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username="api-user",
            email="api@example.com",
            password="Test1234!",
        )
        cls.customer = cls.user.customer
        cls.customer.phone_number = "+15550001"
        cls.customer.save(update_fields=["phone_number"])

        cls.brand = Brand.objects.create(
            name="Test Brand",
            meta_title="Test Brand Watches",
            meta_description="Test brand meta description.",
        )
        cls.category = Category.objects.create(title="Luxury")
        cls.product = Product.objects.create(
            title="Test Luxury Watch",
            brand=cls.brand,
            category=cls.category,
            price=Decimal("1000.00"),
            is_discount=False,
            is_available=True,
            is_special=True,
            gender="M",
            origin="CH",
            strap_material="L",
            usage="C",
            design="M",
            engine="A",
            is_luxury=True,
            description="A test luxury watch.",
            meta_title="Test Luxury Watch",
            meta_description="A test luxury watch.",
            stash=5,
            click_count=10,
        )
        cls.color = ProductColor.objects.create(
            product=cls.product,
            color="Black",
            hex_code="#000000",
        )
        Comment.objects.create(
            customer=cls.customer,
            product=cls.product,
            body="Excellent test watch.",
        )
        WishList.objects.create(customer=cls.customer, product=cls.product)

    def setUp(self):
        self.client = APIClient()

    def test_product_list_endpoint(self):
        with CaptureQueriesContext(connection) as queries:
            response = self.client.get("/api/products/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)
        self.assertEqual(len(queries), 1)
        self.assertEqual(
            set(response.json()[0]),
            {
                "id",
                "title",
                "slug",
                "price",
                "brand",
                "category",
                "is_available",
                "stash",
            },
        )
        self.assertEqual(response.json()[0]["category"]["name"], "Luxury")

    def test_product_detail_endpoint_increments_click_count(self):
        old_click_count = self.product.click_count
        with CaptureQueriesContext(connection) as queries:
            response = self.client.get(f"/api/products/{self.product.slug}/")

        self.assertEqual(response.status_code, 200)
        self.assertLessEqual(len(queries), 6)
        self.assertEqual(
            response.json()["click_count"], old_click_count + 1
        )
        self.assertEqual(
            response.json()["colors"],
            [{"color": "Black", "hex_code": "#000000"}],
        )
        self.assertEqual(
            response.json()["comments"][0]["customer_name"], "api-user"
        )

        self.product.refresh_from_db()
        self.assertEqual(self.product.click_count, old_click_count + 1)

    def test_luxury_special_endpoint(self):
        with CaptureQueriesContext(connection) as queries:
            response = self.client.get("/api/luxury-special/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(queries), 2)
        self.assertEqual(len(response.json()["products"]), 1)
        self.assertEqual(
            set(response.json()["products"][0]),
            {"title", "price", "gender", "strap_material", "engine"},
        )
        self.assertEqual(response.json()["products"][0]["engine"], "Automatic")
        self.assertEqual(
            Decimal(str(response.json()["average_luxury_price"])),
            Decimal("1000.00"),
        )

    def test_wishlist_requires_authentication(self):
        response = self.client.get("/api/me/wishlist/")
        self.assertIn(response.status_code, (401, 403))

    def test_wishlist_endpoint(self):
        self.client.force_authenticate(user=self.user)
        with CaptureQueriesContext(connection) as queries:
            response = self.client.get("/api/me/wishlist/")

        self.assertEqual(response.status_code, 200)
        self.assertLessEqual(len(queries), 3)
        self.assertEqual(
            response.json()["customer"],
            {
                "username": "api-user",
                "email": "api@example.com",
                "phone_number": "+15550001",
            },
        )
        self.assertEqual(len(response.json()["wishlist"]), 1)
        self.assertEqual(
            set(response.json()["wishlist"][0]),
            {"title", "slug", "price", "stash", "main_image"},
        )

    def test_wishlist_unique_together(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                WishList.objects.create(
                    customer=self.customer,
                    product=self.product,
                )

    def test_category_slug_is_generated(self):
        category = Category.objects.create(title="Dress Watches")
        self.assertEqual(category.slug, "dress-watches")

    def product_payload(self, **overrides):
        payload = {
            "title": "New Test Watch",
            "brand": self.brand.pk,
            "category": self.category.pk,
            "price": "500.00",
            "is_discount": False,
            "is_available": True,
            "is_special": False,
            "gender": "M",
            "origin": "CH",
            "strap_material": "L",
            "usage": "D",
            "design": "M",
            "engine": "Q",
            "is_luxury": False,
            "description": "A new test watch.",
            "meta_title": "New Test Watch",
            "meta_description": "A new test watch.",
            "stash": 3,
            "click_count": 0,
            "features": {},
        }
        payload.update(overrides)
        return payload

    def test_product_create_endpoint(self):
        response = self.client.post(
            "/api/products/", self.product_payload(), format="json"
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["slug"], "new-test-watch")

    def test_product_create_rejects_invalid_price_in_english(self):
        response = self.client.post(
            "/api/products/",
            self.product_payload(price="0.00"),
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["price"][0],
            "Price must be greater than zero.",
        )
