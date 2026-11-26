from django.urls import path
from . import views

urlpatterns = [
    path('', views.food_orders, name='food_orders'),
]