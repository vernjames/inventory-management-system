from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ProductForm
from .models import Product
from django.contrib import messages

# Create your views here.
@login_required 
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.instance.created_by = request.user
            form.instance.updated_by = request.user
            form.save()
            messages.success(request, f"Product has been created!")
            return redirect('product_create')
    else:
        form = ProductForm()
    return render(request, 'products/product_create.html', {'form' : form})
    

@login_required
def product_list(request):
    context = {
        'products': Product.objects.filter(is_active=True)
    }
    return render(request, 'products/product_list.html', context)

@login_required
def product_details(request, pk):
    
    context = {
        'product': get_object_or_404(Product, pk=pk, is_active=True)
    }

    return render(request, 'products/product_detail.html', context)

@login_required
def product_update(request, pk):
    
    product = get_object_or_404(Product, pk=pk, is_active=True)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.instance.updated_by = request.user
            form.save()
            messages.success(request, f"Product has been updated!")
            return redirect('product_details', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    return render(request, 'products/product_update.html', {'form': form})


@login_required
def product_delete(request, pk):

    product = get_object_or_404(Product, pk=pk, is_active=True)
    if request.method == 'POST':
        product.is_active = False
        product.save()
        messages.success(request, f"Product has been deleted!")
        return redirect('product_list')
    else:
         return render(request, 'products/product_delete.html', {'product': product})
    

