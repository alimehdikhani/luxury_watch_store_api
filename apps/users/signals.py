from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Customer

User = get_user_model()


@receiver(post_save, sender=User)
def create_customer_profile(sender, instance, created, **kwargs):
    """Create the matching Customer profile whenever a User is created."""
    if created:
        Customer.objects.get_or_create(user=instance)
