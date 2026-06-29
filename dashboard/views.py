from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from products.models import Product
from suppliers.models import Supplier
from customers.models import Customer
from orders.models import Order, OrderItems
from django.db.models import Sum
from django.db.models import F
# Create your views here.

@login_required
def home(request):
    context = {
        'total_products': Product.objects.count(),
        'total_quantity': Product.objects.aggregate(Sum('prod_quantity'))['prod_quantity__sum'],
        'total_suppliers': Supplier.objects.count(),
        'total_customers': Customer.objects.count(),
        'total_orders': Order.objects.count(),
        'low_stock_products': Product.objects.filter(prod_quantity__lte=F('prod_minimum'))
    }
    return render(request, 'dashboard/home.html', context)


@login_required
def chart_data(request):
    data = {
        'total_revenue':  list(OrderItems.objects.values('ord_id__order_date').annotate(total=Sum(F('items_qty') * F('items_price'))))
    }
    return JsonResponse(data, safe=False)