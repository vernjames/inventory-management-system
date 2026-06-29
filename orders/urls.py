from django.urls import path
from .views import order_create
from .views import order_list
from .views import order_detail
from .views import order_update
from .views import order_delete

urlpatterns = [
    path('create/', order_create, name='order_create'),
    path('', order_list, name='order_list'),
    path('<int:pk>/detail', order_detail, name='order_detail'),
    path('<int:pk>/update', order_update, name='order_update'),
    path("<int:pk>/delete", order_delete, name="order_delete")
]
