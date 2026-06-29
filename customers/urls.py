from django.urls import path
from .views import customer_create
from .views import customer_list
from .views import customer_details
from .views import customer_update
from .views import customer_delete


urlpatterns = [
    path('create/', customer_create, name='customer_create'),
    path('', customer_list, name='customer_list'),
    path('<int:pk>/detail', customer_details, name='customer_detail'),
    path('<int:pk>/update', customer_update, name='customer_update'),
    path('<int:pk>/delete', customer_delete, name='customer_delete')
]