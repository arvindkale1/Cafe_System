from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import Profile
from .models import Dish, Order
from django.utils.timezone import now


@login_required
def menu(request):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'customer':
        return redirect('cafe_dashboard')
    dishes = Dish.objects.filter(quantity__gt=0)
    return render(request, 'menu.html', {'dishes': dishes})

@login_required
def add_dish(request):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'cafe':
        return redirect('menu')

    if request.method == 'POST':
        Dish.objects.create(
            name=request.POST['name'],
            description=request.POST['description'],
            dish_type=request.POST['dish_type'],
            price=request.POST['price'],
            quantity=request.POST['quantity'],
            image=request.FILES.get('image')
        )
        return redirect('cafe_dashboard')
    return render(request, 'add_dish.html')

@login_required
def cafe_dashboard(request):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'cafe':
        return redirect('menu')

    today = now().date()

    pending_orders = Order.objects.filter(status="Pending")
    completed_today = Order.objects.filter(
        status="Completed",
        id__in=Order.objects.filter(status="Completed")
    ).count()

    completed_orders = Order.objects.filter(status="Completed")
    dishes = Dish.objects.all()

    return render(request, 'cafe_dashboard.html', {
        'orders': pending_orders,
        'completed_today': completed_today,
        'completed_orders': completed_orders,
        'dishes': dishes
    })



@login_required
def place_order(request, dish_id):
    if request.POST.get('key') == '1234':   # dummy payment key
        dish = Dish.objects.get(id=dish_id)

        Order.objects.create(
            customer=request.user,
            dish=dish,
            status='Pending'
        )

        dish.quantity -= 1
        dish.save()

    return redirect('orders')

@login_required
def orders(request):
    orders = Order.objects.filter(customer=request.user)
    return render(request, 'orders.html', {'orders': orders})

@login_required
def complete_order(request, id):
    order = Order.objects.get(id=id)
    order.status = 'Completed'
    order.save()

    return redirect('cafe_dashboard')

