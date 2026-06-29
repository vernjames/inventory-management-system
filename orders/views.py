from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.forms import inlineformset_factory
from .forms import OrderForm, OrderItemsForm
from .models import Order, OrderItems
from django.contrib import messages
OrderItemsFormSet = inlineformset_factory(Order, OrderItems, form=OrderItemsForm, extra=1)

# Create your views here.


@login_required
def order_create(request):
    
    if request.method == 'POST':
        o_form = OrderForm(request.POST)
        if o_form.is_valid():
            o_form.instance.created_by = request.user
            o_form.save()
            formset = OrderItemsFormSet(request.POST, instance=o_form.instance)
            if formset.is_valid():
                formset.save()
                messages.success(request, f"Order has been created!")
                return redirect('order_create')
    else:
        o_form = OrderForm()
        formset = OrderItemsFormSet(instance=Order())
    
    context = {
        'o_form': o_form,
        'formset': formset
    }
    
    return render(request, 'orders/order_create.html', context)

@login_required
def order_list(request):
    context = {
        'orders': Order.objects.filter(is_active=True)
    }
    return render(request, 'orders/order_list.html', context)

@login_required
def order_detail(request, pk):

    order = get_object_or_404(Order, pk=pk, is_active=True)

    context = {
        'order': order,
        'items': order.orders.all()
    }

    return render(request, 'orders/order_detail.html', context)


@login_required
def order_update(request, pk):

    order = get_object_or_404(Order, pk=pk, is_active=True)

    if request.method == 'POST':
        o_form = OrderForm(request.POST, instance=order)
        if o_form.is_valid():
            o_form.save()
            formset = OrderItemsFormSet(request.POST, instance=order)
            if formset.is_valid():
                formset.save()
                messages.success(request, f"Order has been updated!")
                return redirect('order_detail', pk=order.pk)
    else:
        o_form = OrderForm(instance=order)
        formset = OrderItemsFormSet(instance=order)
    context = {
        'o_form': o_form,
        'formset': formset
    }
    
    return render(request, 'orders/order_update.html', context)

@login_required
def order_delete(request, pk):

    order = get_object_or_404(Order, pk=pk, is_active=True)

    if request.method == 'POST':
        order.is_active = False
        order.save()
        messages.success(request, f"Product has been deleted!")
        return redirect('order_list')
    else:
         return render(request, 'orders/order_delete.html', {'order': order})