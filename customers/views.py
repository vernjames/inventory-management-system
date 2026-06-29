from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import CustomerForm
from .models import Customer
from django.contrib import messages

# Create your views here.


@login_required
def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f" Customer has been created!")
            return redirect('customer_create')
    else:
        form = CustomerForm()
    return render(request, 'customers/customer_create.html', {'form': form})


@login_required
def customer_list(request):

    context = {
        'customer': Customer.objects.filter(is_active=True)
    }

    return render(request, 'customers/customer_list.html', context)

@login_required
def customer_details(request, pk):

    context = {
        'customer': get_object_or_404(Customer, pk=pk, is_active=True)
    }

    return render(request, 'customers/customer_detail.html', context)

@login_required
def customer_update(request, pk):

    customer = get_object_or_404(Customer, pk=pk, is_active=True)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, f" Customer has been update!")
            return redirect('customer_detail', pk=customer.pk )
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'customers/customer_update.html', {'form': form})


@login_required
def customer_delete(request, pk):

    customer = get_object_or_404(Customer, pk=pk, is_active=True)

    if request.method == 'POST':
        customer.is_active = False
        customer.save()
        messages.success(request, f" Customer has been deleted!")
        return redirect('customer_list')
    else:
        return render(request, 'customers/customer_delete.html', {'customer': customer})