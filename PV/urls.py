from django.urls import path
from . import views

app_name = 'PV'  # Префикс для имен маршрутов

urlpatterns = [
    path('', views.home, name='home'),
]