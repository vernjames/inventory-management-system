from django.db import models
from django.db.models import UniqueConstraint
from django.db.models import Q
from django.conf import settings

# Create your models here.
class Supplier(models.Model):
    sup_lname = models.CharField(max_length=35, verbose_name="Last Name")
    sup_fname = models.CharField(max_length=35, verbose_name="First Name")
    sup_initial = models.CharField(max_length=1, blank=True, null=True, verbose_name="Initial")
    sup_company = models.CharField(max_length=35, verbose_name="Company Name")
    sup_phone = models.CharField(max_length=20, verbose_name="Phone Number")
    is_active = models.BooleanField(default=True)
    sup_address = models.TextField(verbose_name="Address")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by =  models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='supplier_created_by')
    updated_by =  models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='supplier_updated_by')

    AUDIT_FIELDS = ['sup_lname', 'sup_fname', 'sup_company', 'sup_phone', 'sup_address']
    class Meta:
        constraints = [
                UniqueConstraint(fields=['sup_company'], condition=Q(is_active=True), name='supplier_sup_company_unique_active')
                    ]
        
    def __str__(self):
        return self.sup_company