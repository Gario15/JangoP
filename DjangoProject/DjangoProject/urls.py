from django.urls import path
from PV import views

urlpatterns = [
    path('', views.index, name='home'),
]