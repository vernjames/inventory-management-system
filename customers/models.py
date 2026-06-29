from django.db import models

# Create your models here.

class Customer(models.Model):
   cus_lname = models.CharField(max_length=50)
   cus_fname = models.CharField(max_length=50)
   cus_initial = models.CharField(max_length=1, blank=True, null=True)
   cus_address = models.TextField()
   is_active = models.BooleanField(default=True)


   def __str__(self):
      return self.cus_lname
