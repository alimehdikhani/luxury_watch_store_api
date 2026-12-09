"""Seed the database with realistic English demo data and product images.

Usage:
    python seed_data.py
"""

import os
import random
import time
from decimal import Decimal

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")
django.setup()

from django.conf import settings  # noqa: E402
from django.contrib.auth import get_user_model  # noqa: E402
from django.core.files.base import ContentFile  # noqa: E402

from apps.store.models import (  # noqa: E402
    Brand,
    Category,
    Comment,
    Product,
    ProductColor,
    ProductImage,
    WishList,
)
from apps.users.models import Customer  # noqa: E402

User = get_user_model()

try:
    import requests
except ImportError as exc:
    raise SystemExit(
        "The 'requests' package is required. Install it with: pip install requests"
    ) from exc


# Keep uploaded files under the project's media/ directory.
os.makedirs(settings.MEDIA_ROOT, exist_ok=True)


PICSUM_URL = "https://picsum.photos/400/400"
FALLBACK_IMAGE_URL = "https://httpbin.org/image/jpeg"
WIKIMEDIA_API_URL = "https://commons.wikimedia.org/w/api.php"

HEADERS = {
    "User-Agent": (
        "LuxuryWatchStoreSeed/1.0 "
        "(Django demo data script; educational project)"
    )
}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)

USE_PICSUM = True
FALLBACK_IMAGE_URLS = []


BRANDS = {
    "Rolex": {
        "meta_title": "Rolex Watches | Swiss Luxury Timepieces",
        "meta_description": (
            "Explore iconic Rolex watches including the Submariner, Daytona, "
            "Datejust, and GMT-Master II."
        ),
    },
    "Omega": {
        "meta_title": "Omega Watches | Speedmaster and Seamaster",
        "meta_description": (
            "Discover Omega Speedmaster, Seamaster, De Ville, and Constellation "
            "watches built for precision and adventure."
        ),
    },
    "Casio": {
        "meta_title": "Casio Watches | G-Shock, Edifice, and Vintage",
        "meta_description": (
            "Shop durable and functional Casio watches, from G-Shock and "
            "Edifice to timeless Vintage digital models."
        ),
    },
    "Seiko": {
        "meta_title": "Seiko Watches | Presage, Prospex, and Seiko 5",
        "meta_description": (
            "Discover Japanese craftsmanship with Seiko Presage, Prospex, and "
            "Seiko 5 watches."
        ),
    },
    "Tissot": {
        "meta_title": "Tissot Watches | Swiss Precision for Every Day",
        "meta_description": (
            "Explore Tissot Le Locle and PRX watches, combining Swiss "
            "watchmaking with accessible luxury."
        ),
    },
    "TAG Heuer": {
        "meta_title": "TAG Heuer Watches | Carrera and Aquaracer",
        "meta_description": (
            "Shop TAG Heuer Carrera and Aquaracer watches inspired by motor "
            "racing and water sports."
        ),
    },
}

CATEGORIES = ["Sport", "Classic", "Luxury"]

GENDERS = ["M", "W", "U"]
ORIGINS = ["CH", "JP", "DE"]
STRAP_MATERIALS = ["L", "S", "R"]
USAGES = ["D", "S", "C"]
DESIGNS = ["M", "V", "C"]
ENGINES = ["Q", "A", "M"]

MOVEMENTS = {
    "Q": "Quartz",
    "A": "Automatic",
    "M": "Mechanical",
}

CASE_MATERIALS = [
    "Stainless steel",
    "Rose gold",
    "Yellow gold",
    "Titanium",
    "Carbon fiber",
    "Two-tone steel and gold",
]

COLOR_HEX_CODES = {
    "Black": "#000000",
    "Silver": "#C0C0C0",
    "Blue": "#0000FF",
    "Green": "#008000",
    "White": "#FFFFFF",
    "Brown": "#A52A2A",
    "Burgundy": "#800020",
    "Rose Gold": "#B76E79",
    "Navy": "#000080",
    "Charcoal": "#36454F",
    "Beige": "#F5F5DC",
    "Orange": "#FFA500",
}

COLOR_POOL = list(COLOR_HEX_CODES.keys())

COMMENT_POOL = [
    "Excellent build quality and a beautiful finish. Highly recommended.",
    "The watch looks even better in person than it does in the photos.",
    "Fast shipping and very secure packaging. I am very satisfied.",
    "Great value for the price. It has become my everyday watch.",
    "The bracelet was a little loose, but it was easy to adjust.",
    "The dial is stunning and the movement keeps excellent time.",
    "I have been wearing it for a week and it still looks flawless.",
    "A classic design that works with both casual and formal outfits.",
    "The lume is bright and easy to read in low light.",
    "Exactly as described. I would buy from this store again.",
    "The case feels solid and premium on the wrist.",
    "Comfortable, accurate, and stylish. A great purchase.",
]

CUSTOMER_SEED = [
    ("testuser1", "testuser1@example.com", "John", "Doe", "Test1234!"),
    ("testuser2", "testuser2@example.com", "Jane", "Doe", "Test1234!"),
]

PRODUCTS = [
    {
        "title": "Rolex Submariner Date 126610LN",
        "brand": "Rolex",
        "category": "Luxury",
        "price": Decimal("12500.00"),
        "description": (
            "A black dial and steel bracelet make this one of Rolex's most "
            "iconic dive watches. Water resistant to 300 metres."
        ),
    },
    {
        "title": "Rolex Datejust 41",
        "brand": "Rolex",
        "category": "Luxury",
        "price": Decimal("9800.00"),
        "description": (
            "A timeless design with a Jubilee bracelet, the Datejust is an "
            "excellent choice for both formal and everyday wear."
        ),
    },
    {
        "title": "Rolex Cosmograph Daytona 116500LN",
        "brand": "Rolex",
        "category": "Luxury",
        "price": Decimal("24500.00"),
        "description": (
            "A motorsport-inspired chronograph with a ceramic bezel and a "
            "high-performance automatic movement. A true collector's piece."
        ),
    },
    {
        "title": "Rolex GMT-Master II Batman",
        "brand": "Rolex",
        "category": "Luxury",
        "price": Decimal("14800.00"),
        "description": (
            "Known for its blue and black ceramic bezel, the GMT-Master II "
            "offers a second time zone for frequent travellers."
        ),
    },
    {
        "title": "Omega Speedmaster Professional Moonwatch",
        "brand": "Omega",
        "category": "Sport",
        "price": Decimal("6200.00"),
        "description": (
            "The legendary chronograph that went to the Moon. Its manual-wind "
            "movement and iconic design make it instantly recognisable."
        ),
    },
    {
        "title": "Omega Seamaster Diver 300M",
        "brand": "Omega",
        "category": "Sport",
        "price": Decimal("4800.00"),
        "description": (
            "A professional dive watch with a wave-pattern dial and 300-metre "
            "water resistance. A favourite among divers and collectors."
        ),
    },
    {
        "title": "Omega De Ville Prestige",
        "brand": "Omega",
        "category": "Classic",
        "price": Decimal("3900.00"),
        "description": (
            "A slim, elegant watch with a leather strap. A sophisticated choice "
            "for formal occasions and business wear."
        ),
    },
    {
        "title": "Omega Constellation",
        "brand": "Omega",
        "category": "Classic",
        "price": Decimal("5200.00"),
        "description": (
            "A refined steel watch with a star-pattern dial. The Constellation "
            "combines feminine elegance with high precision."
        ),
    },
    {
        "title": "Casio G-Shock GA-2100",
        "brand": "Casio",
        "category": "Sport",
        "price": Decimal("180.00"),
        "description": (
            "A modern G-Shock with an octagonal case and a lightweight build. "
            "Highly resistant to shock and water."
        ),
    },
    {
        "title": "Casio Edifice EFR-573D",
        "brand": "Casio",
        "category": "Sport",
        "price": Decimal("240.00"),
        "description": (
            "A sporty chronograph with a steel bracelet. An ideal everyday "
            "watch with a sharp, modern look."
        ),
    },
    {
        "title": "Casio Vintage A158WA",
        "brand": "Casio",
        "category": "Classic",
        "price": Decimal("120.00"),
        "description": (
            "A timeless retro digital watch with a slim case and a simple, "
            "easy-to-read display."
        ),
    },
    {
        "title": "Seiko Presage Cocktail Time",
        "brand": "Seiko",
        "category": "Classic",
        "price": Decimal("650.00"),
        "description": (
            "A textured dial inspired by cocktail glasses and a elegant "
            "leather strap. Japanese design at its finest."
        ),
    },
    {
        "title": "Seiko Prospex Turtle SRP777",
        "brand": "Seiko",
        "category": "Sport",
        "price": Decimal("720.00"),
        "description": (
            "An iconic dive watch with a turtle-shell case, 200-metre water "
            "resistance, and a reliable automatic movement."
        ),
    },
    {
        "title": "Seiko 5 Sports SRPD55",
        "brand": "Seiko",
        "category": "Sport",
        "price": Decimal("280.00"),
        "description": (
            "An affordable automatic watch with a durable case and a sporty "
            "look. Perfect for everyday wear."
        ),
    },
    {
        "title": "Tissot Le Locle Powermatic 80",
        "brand": "Tissot",
        "category": "Classic",
        "price": Decimal("590.00"),
        "description": (
            "A classic Swiss watch with an 80-hour power reserve and an "
            "elegant dial. An accessible introduction to Swiss watchmaking."
        ),
    },
    {
        "title": "Tissot PRX Powermatic 80",
        "brand": "Tissot",
        "category": "Sport",
        "price": Decimal("700.00"),
        "description": (
            "Inspired by 1970s design, the PRX features an integrated bracelet "
            "and a modern, sporty profile."
        ),
    },
    {
        "title": "TAG Heuer Carrera Calibre 5",
        "brand": "TAG Heuer",
        "category": "Classic",
        "price": Decimal("2300.00"),
        "description": (
            "A refined racing-inspired watch with the Calibre 5 automatic "
            "movement and a clean, legible dial."
        ),
    },
    {
        "title": "TAG Heuer Aquaracer Professional 200",
        "brand": "TAG Heuer",
        "category": "Sport",
        "price": Decimal("2100.00"),
        "description": (
            "A durable sports watch designed for water activities. The steel "
            "bracelet and sporty dial work equally well in the city."
        ),
    },
]


def fetch_binary(url, retries=2):
    """Download a URL and return its bytes after validating it is an image."""
    last_error = None

    for _ in range(retries):
        try:
            response = SESSION.get(url, timeout=30, allow_redirects=True)
            response.raise_for_status()

            content_type = response.headers.get("Content-Type", "").lower()
            if not content_type.startswith("image/"):
                raise ValueError(f"Unexpected content type: {content_type}")
            if len(response.content) < 500:
                raise ValueError("Downloaded image is too small")

            return response.content
        except Exception as exc:  # noqa: BLE001 - retry any download problem
            last_error = exc
            time.sleep(0.5)

    raise last_error


def fetch_wikimedia_image_urls(limit=60):
    """Build a pool of real watch images from Wikimedia Commons."""
    search_terms = [
        "wristwatch",
        "luxury watch",
        "rolex watch",
        "omega watch",
        "casio watch",
        "seiko watch",
    ]
    urls = []

    for term in search_terms:
        try:
            response = SESSION.get(
                WIKIMEDIA_API_URL,
                params={
                    "action": "query",
                    "generator": "search",
                    "gsrsearch": f"filetype:bitmap {term}",
                    "gsrnamespace": 6,
                    "gsrlimit": 50,
                    "prop": "imageinfo",
                    "iiprop": "url",
                    "iiurlwidth": 400,
                    "format": "json",
                },
                timeout=30,
            )
            response.raise_for_status()

            pages = response.json().get("query", {}).get("pages", {})
            for page in pages.values():
                image_info = page.get("imageinfo", [])
                if image_info and image_info[0].get("thumburl"):
                    urls.append(image_info[0]["thumburl"])
        except Exception as exc:  # noqa: BLE001 - try the next search term
            print(f"Warning: Wikimedia image search failed for '{term}': {exc}")

        if len(urls) >= limit:
            break

    # Remove duplicates while preserving the collected order.
    urls = list(dict.fromkeys(urls))
    random.shuffle(urls)
    return urls[:limit]


def fetch_fallback_image():
    """Return a real image from Wikimedia Commons, with httpbin as last resort."""
    global FALLBACK_IMAGE_URLS

    if not FALLBACK_IMAGE_URLS:
        FALLBACK_IMAGE_URLS = fetch_wikimedia_image_urls()

    for _ in range(3):
        if FALLBACK_IMAGE_URLS:
            url = random.choice(FALLBACK_IMAGE_URLS)
        else:
            url = FALLBACK_IMAGE_URL

        try:
            return fetch_binary(url)
        except Exception as exc:  # noqa: BLE001 - try another fallback image
            print(f"Warning: could not download fallback image: {exc}")

    return fetch_binary(FALLBACK_IMAGE_URL)


def get_image_bytes():
    """Try picsum.photos first, then fall back to real watch photos."""
    global USE_PICSUM

    if USE_PICSUM:
        url = f"{PICSUM_URL}?random={random.randint(1, 999999)}"
        try:
            return fetch_binary(url)
        except Exception as exc:  # noqa: BLE001 - switch to fallback source
            USE_PICSUM = False
            print(
                "Info: picsum.photos is not accessible from this network "
                f"({exc}). Using Wikimedia Commons watch photos instead."
            )

    return fetch_fallback_image()


def create_brands():
    brands = {}
    for name, meta in BRANDS.items():
        brand, _ = Brand.objects.get_or_create(name=name, defaults=meta)
        brands[name] = brand
    return brands


def create_categories():
    categories = {}
    for title in CATEGORIES:
        category, _ = Category.objects.get_or_create(title=title)
        categories[title] = category
    return categories


def create_customers():
    customers = []
    for index, (
        username,
        email,
        first_name,
        last_name,
        password,
    ) in enumerate(CUSTOMER_SEED, start=1):
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
            },
        )
        if created:
            user.set_password(password)
            user.save()

        customer, _ = Customer.objects.get_or_create(
            user=user,
            defaults={"phone_number": f"+1555000{index}"},
        )
        if not customer.phone_number:
            customer.phone_number = f"+1555000{index}"
            customer.save(update_fields=["phone_number"])
        customers.append(customer)
    return customers


def randomized_price(base_price):
    jitter = Decimal(str(random.uniform(0.97, 1.03)))
    price = (base_price * jitter).quantize(Decimal("0.01"))
    return max(Decimal("100.00"), min(Decimal("25000.00"), price))


def build_product_defaults(data, brands, categories):
    engine = random.choice(ENGINES)
    is_available = random.random() > 0.15
    is_luxury = random.random() < 0.35
    if data["brand"] in {"Rolex", "Omega", "TAG Heuer"} and random.random() < 0.75:
        is_luxury = True

    description = data["description"]
    meta_title = (
        f"{data['title']} | {data['brand']} {data['category']} Watch"
    )[:150]
    meta_description = description[:155]

    return {
        "brand": brands[data["brand"]],
        "category": categories[data["category"]],
        "price": randomized_price(data["price"]),
        "is_discount": random.random() < 0.25,
        "is_available": is_available,
        "is_special": random.random() < 0.20,
        "gender": random.choice(GENDERS),
        "origin": random.choice(ORIGINS),
        "strap_material": random.choice(STRAP_MATERIALS),
        "usage": random.choice(USAGES),
        "design": random.choice(DESIGNS),
        "engine": engine,
        "is_luxury": is_luxury,
        "description": description,
        "meta_title": meta_title,
        "meta_description": meta_description,
        "features": {
            "movement": MOVEMENTS[engine],
            "case_material": random.choice(CASE_MATERIALS),
            "water_resistance": f"{random.choice([30, 50, 100, 200, 300])} m",
            "glass": random.choice(
                ["Sapphire crystal", "Mineral crystal", "Hardlex crystal"]
            ),
            "warranty": f"{random.choice([2, 3, 5])} years",
        },
        "stash": random.randint(1, 30) if is_available else 0,
        "click_count": random.randint(0, 5000),
    }


def create_product(data, brands, categories):
    defaults = build_product_defaults(data, brands, categories)
    return Product.objects.get_or_create(title=data["title"], defaults=defaults)


def ensure_main_image(product):
    if product.main_image:
        return

    image_bytes = get_image_bytes()
    filename = f"product_{product.pk}_main.jpg"
    product.main_image.save(filename, ContentFile(image_bytes), save=True)


def ensure_gallery_images(product, minimum=2):
    existing_count = ProductImage.objects.filter(product=product).count()
    if existing_count >= minimum:
        return

    for index in range(existing_count, minimum):
        image_bytes = get_image_bytes()
        filename = f"product_{product.pk}_gallery_{index + 1}.jpg"
        gallery_image = ProductImage(product=product)
        gallery_image.image.save(filename, ContentFile(image_bytes), save=True)


def ensure_colors(product):
    existing_colors = set(
        ProductColor.objects.filter(product=product).values_list("color", flat=True)
    )
    if len(existing_colors) >= 2:
        return

    available_colors = [
        color for color in COLOR_POOL if color not in existing_colors
    ]
    random.shuffle(available_colors)

    for color in available_colors[: 2 - len(existing_colors)]:
        ProductColor.objects.get_or_create(
            product=product,
            color=color,
            defaults={"hex_code": COLOR_HEX_CODES[color]},
        )


def ensure_comments(product, customers):
    existing_bodies = set(
        Comment.objects.filter(product=product).values_list("body", flat=True)
    )
    if len(existing_bodies) >= 2:
        return

    available_comments = [
        body for body in COMMENT_POOL if body not in existing_bodies
    ]
    random.shuffle(available_comments)

    for body in available_comments[: 2 - len(existing_bodies)]:
        Comment.objects.get_or_create(
            customer=random.choice(customers),
            product=product,
            body=body,
        )


def create_wishlist_items(customers):
    """Give the first demo customer a small wishlist for API testing."""
    if not customers:
        return 0

    created_count = 0
    products = list(Product.objects.order_by("id")[:3])
    for product in products[:2]:
        _, created = WishList.objects.get_or_create(
            customer=customers[0],
            product=product,
        )
        if created:
            created_count += 1
    return created_count


def main():
    brands = create_brands()
    categories = create_categories()
    customers = create_customers()

    created_count = 0

    for data in PRODUCTS:
        product, created = create_product(data, brands, categories)
        if created:
            created_count += 1
            print(f"Created product: {product.title}")

        ensure_main_image(product)
        ensure_gallery_images(product)
        ensure_colors(product)
        ensure_comments(product, customers)

    wishlist_count = create_wishlist_items(customers)

    print(
        "Successfully seeded database with English data and images!"
    )
    print(f"New products created in this run: {created_count}")
    print(f"New wishlist items created in this run: {wishlist_count}")


if __name__ == "__main__":
    main()
