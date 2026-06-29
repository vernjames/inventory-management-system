from django.urls import path
from .views import supplier_create
from .views import supplier_list
from .views import supplier_update
from .views import supplier_delete


urlpatterns = [
    path('create/', supplier_create, name='supplier_create'),
    path('', supplier_list, name='supplier_list'),
    path('<int:pk>/update', supplier_update, name="supplier_update"),
    path('<int:pk>/delete', supplier_delete, name="supplier_delete")
]
