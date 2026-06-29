from django.forms import ModelForm
from products.models import Product 

class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = ['prod_code', 'prod_name', 'prod_description', 'prod_price', 'prod_quantity', 'prod_minimum', 'sup_id']