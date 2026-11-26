from django.shortcuts import render
from .models import FoodOrder

def food_orders(request):
    orders = FoodOrder.objects.all()

    return render(request, 'orders/food_orders.html', {
        'orders': orders
    })


