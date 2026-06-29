from django.forms import ModelForm
from .models import Order
from .models import OrderItems



class OrderForm(ModelForm):
    class Meta:
        model = Order
        fields = ['cus_id']

class OrderItemsForm(ModelForm):
    class Meta:
        model = OrderItems
        fields = ['prod_id', 'items_qty', 'items_price']