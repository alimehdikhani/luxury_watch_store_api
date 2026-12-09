from django.contrib.auth.models import AbstractUser
from django.db import models

class Customer(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    wishlist = models.ManyToManyField('store.Product', related_name='wishlisted_by', blank=True)

    def __str__(self):
        return self.username