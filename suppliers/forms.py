from django.forms import ModelForm
from .models import Supplier
from django import forms
from django.core.exceptions import ValidationError


class SupplierForm(ModelForm):
    class Meta:
        model = Supplier
        fields = ['sup_lname', 'sup_fname', 'sup_initial', 'sup_company', 'sup_phone', 'sup_address']

    def __init__(self, *args,  **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs['class'] = 'input'
            if name in ['sup_company', 'sup_address']:
                field.widget.attrs['class'] += ' resize-none'
    
    def clean_sup_company(self):
        value = self.cleaned_data['sup_company']
        if Supplier.objects.filter(sup_company=value, is_active=True).exclude(pk=self.instance.pk).exists():
                raise ValidationError("This company name already exists.")
        return value