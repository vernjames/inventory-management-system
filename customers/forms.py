from django.forms import ModelForm
from .models import Customer



class CustomerForm(ModelForm):
    class Meta:
        model = Customer
        fields = ['cus_lname', 'cus_fname', 'cus_initial', 'cus_address']