from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from .forms import SupplierForm
from .models import Supplier
from django.contrib import messages
# Create your views here.

@login_required
@permission_required('suppliers.add_supplier', raise_exception=True)
def supplier_create(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.instance.created_by = request.user
            form.instance.updated_by = request.user
            form.save()
            messages.success(request, f"Supplier has been created!")
            return redirect('supplier_create')
    else:
        form = SupplierForm()
    return render(request, 'suppliers/supplier_create.html', {'form': form})


@login_required
def supplier_list(request):
    context = {
        'suppliers': Supplier.objects.filter(is_active=True).order_by('id')
    }
    return render(request, 'suppliers/supplier_list.html', context)
    

@login_required
@permission_required('suppliers.change_supplier', raise_exception=True)
def supplier_update(request, pk):

    supplier = get_object_or_404(Supplier, pk=pk, is_active=True)

    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.instance.updated_by = request.user
            form.save()
            messages.success(request, f"Supplier has been updated!")
            return redirect('supplier_update', pk=supplier.pk)
    else:
        form = SupplierForm(instance=supplier)
    return render(request, 'suppliers/supplier_update.html', {'form': form})


@login_required
@permission_required('suppliers.delete_supplier', raise_exception=True)
def supplier_delete(request, pk):
    
    supplier = get_object_or_404(Supplier, pk=pk, is_active=True)

    if request.method == 'POST':
        supplier.is_active = False
        supplier.save()
        messages.success(request, f"Supplier has been deleted!")
        return redirect('supplier_list')
    

