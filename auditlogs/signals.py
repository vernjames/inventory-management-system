from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from suppliers.models import Supplier
from products.models import Product
from orders.models import Order
from customers.models import Customer
from .models import AuditLog
from django.contrib.contenttypes.models import ContentType

def build_changes(old, new, fields_to_track):
    changes = {}

    for field in fields_to_track:
        old_value = getattr(old, field)
        new_value = getattr(new, field)

        if new_value != old_value:
            changes[field] = {"old": old_value, "new": new_value}
        
    return changes

def build_created_values(new, fields_to_track):
    values = {}
    for field in fields_to_track:
        value = getattr(new, field)
        values[field] = value
    return values


@receiver(pre_save, sender=[Supplier, Product, Customer, Order])
def universal_pre_save(sender, instance, **kwargs):
    if instance.pk:
        instance._old_value = sender.objects.get(pk=instance.pk)


@receiver(post_save, sender=[Supplier, Product, Customer, Order])
def universal_post_save(sender, instance, created,  **kwargs):
    fields_to_track = sender.AUDIT_FIELDS

    if created:
        action = "CREATE"
        changes = build_created_values(instance, fields_to_track)
    else:
        action = "UPDATE"
        changes = build_changes(instance._old_value, instance, fields_to_track)
    
    
    AuditLog.objects.create(         
        content_type=ContentType.objects.get_for_model(sender),
        object_id=instance.pk,
        action=action, 
        changed_by = instance.created_by if created else instance.updated_by,
        changes = changes
        )

