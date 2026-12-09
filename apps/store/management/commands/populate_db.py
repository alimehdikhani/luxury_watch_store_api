from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Populate the database with English demo data and product images."

    def handle(self, *args, **options):
        from seed_data import main as seed_main

        seed_main()
