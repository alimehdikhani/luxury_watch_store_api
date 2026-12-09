from django.core.management.base import BaseCommand
from apps.store.models import Brand, Category, Product, ProductColor, Comment
from apps.users.models import Customer
from decimal import Decimal
import random

class Command(BaseCommand):
    help = 'Veritabanını gerçekçi test verileriyle doldurur'

    def handle(self, *args, **kwargs):
        self.stdout.write("Veri oluşturma işlemi başladı...")

        # 1. Kullanıcıları Oluştur
        customer1, _ = Customer.objects.get_or_create(username='testcustomer1', defaults={'email': 'test1@example.com'})
        customer2, _ = Customer.objects.get_or_create(username='testcustomer2', defaults={'email': 'test2@example.com'})

        # 2. Markaları Oluştur
        brands = ['Rolex', 'Omega', 'Casio', 'Seiko', 'Tissot', 'TAG Heuer']
        brand_objs = []
        for b in brands:
            brand, _ = Brand.objects.get_or_create(name=b, defaults={'meta_title': b, 'meta_description': f'{b} watches'})
            brand_objs.append(brand)

        # 3. Kategorileri Oluştur
        categories = ['Spor', 'Klasik', 'Lüks']
        category_objs = []
        for c in categories:
            cat, _ = Category.objects.get_or_create(name=c)
            category_objs.append(cat)

        # 4. Ürünleri Oluştur
        titles = [
            "Submariner", "Speedmaster", "G-Shock", "Presage", "PRX", "Carrera",
            "Daytona", "Seamaster", "Edifice", "Prospex", "Le Locle", "Monaco",
            "Datejust", "Constellation", "Oceanus", "Astron", "T-Race", "Aquaracer"
        ]
        
        product_count = 0
        for i in range(20):
            title = random.choice(titles) + f" Model-{i+1}"
            
            product, created = Product.objects.get_or_create(
                title=title,
                defaults={
                    'brand': random.choice(brand_objs),
                    'category': random.choice(category_objs),
                    'price': Decimal(str(round(random.uniform(100.0, 25000.0), 2))),
                    'is_discount': random.choice([True, False]),
                    'is_available': random.choice([True, False]),
                    'is_special': random.choice([True, False]),
                    'gender': random.choice(['M', 'W', 'U']),
                    'origin': random.choice(['CH', 'JP', 'DE']),
                    'strap_material': random.choice(['L', 'S', 'R']),
                    'usage': random.choice(['D', 'S', 'C']),
                    'design': random.choice(['M', 'V', 'C']),
                    'engine': random.choice(['Q', 'A', 'M']),
                    'is_luxury': random.choice([True, False]),
                    'description': f"Bu harika bir {title} saattir.",
                    'stash': random.randint(0, 50)
                }
            )
            
            if created:
                product_count += 1
                # Her ürüne en az 2 renk ekle
                for color in ['Siyah', 'Gümüş', 'Mavi']:
                    ProductColor.objects.get_or_create(title=color, product=product)
                
                # Her ürüne en az 2 yorum ekle
                Comment.objects.get_or_create(customer=customer1, product=product, defaults={'body': 'Harika bir saat, tavsiye ederim.'})
                Comment.objects.get_or_create(customer=customer2, product=product, defaults={'body': 'Fiyatına göre mükemmel.'})

        self.stdout.write(self.style.SUCCESS(f'Başarıyla {product_count} adet ürün eklendi!'))