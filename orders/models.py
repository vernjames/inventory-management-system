from django.db import models

from django.utils import timezone
from django.conf import settings
from customers.models import Customer
from products.models import Product

# Create your models here.
class Order(models.Model):
  order_date = models.DateField(default=timezone.now)
  cus_id = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name='customers_order')
  created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='create_order')
  is_active = models.BooleanField(default=True)



class OrderItems(models.Model):
  ord_id = models.ForeignKey(Order, on_delete=models.PROTECT, related_name='orders')
  prod_id = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='products')
  items_qty = models.IntegerField(default=0)
  items_price = models.DecimalField(max_digits=9, decimal_places=2)