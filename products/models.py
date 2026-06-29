from django.db import models
from django.conf import settings
from suppliers.models import Supplier

# Create your models here.
class Product(models.Model):
  prod_code = models.CharField(max_length=20, unique=True)
  prod_name = models.CharField(max_length=35)
  prod_description = models.TextField()
  prod_price = models.DecimalField(max_digits=9, decimal_places=2)
  prod_quantity = models.IntegerField(default=0)
  prod_minimum = models.IntegerField()
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='created_products')
  updated_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='updated_products')
  is_active = models.BooleanField(default=True)
  sup_id = models.ForeignKey(Supplier, on_delete=models.PROTECT, related_name='products')

  def __str__(self):
    return self.prod_name