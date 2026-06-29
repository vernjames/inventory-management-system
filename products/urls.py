from django.urls import path
from .views import product_create
from .views import product_list
from .views import product_details
from .views import product_update
from .views import product_delete

urlpatterns = [
    path('create/', product_create, name='product_create' ),
    path('', product_list, name='product_list'),
    path('<int:pk>/detail', product_details, name="product_details"),
    path('<int:pk>/update', product_update, name="product_update"),
    path("<int:pk>/delete", product_delete, name="product_delete")
]


