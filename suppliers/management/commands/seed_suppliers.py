from django.core.management.base import BaseCommand
import csv
from suppliers.models import Supplier

class Command(BaseCommand):
    help = 'Seed suppliers from CSV'

    def handle(self, *args,  **kwargs):
        with open('suppliers.csv') as file:
            readers = csv.reader(file)
            next(readers)
            for reader in readers:
                Supplier.objects.create(sup_lname=reader[0], 
                                        sup_fname=reader[1], 
                                        sup_initial=reader[2],
                                        sup_company=reader[3], 
                                        sup_phone=reader[4], 
                                        sup_address=reader[5])
   