from django.urls import path
from .views import home
from .views import chart_data


urlpatterns = [
    path('', home, name='dashboard-home'),
    path('chart/data/', chart_data, name='chart_data')
]
