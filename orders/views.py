
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from .models import FoodOrder
from .forms import FoodOrderForm

def dashboard(request):
    orders = FoodOrder.objects.all().order_by('-id')

    total_orders = orders.count()
    delivered_orders = orders.filter(is_delivered=True).count()
    pending_orders = orders.filter(is_delivered=False).count()
    total_revenue = orders.aggregate(total=Sum('price'))['total'] or 0

    context = {
        'orders': orders,
        'total_orders': total_orders,
        'delivered_orders': delivered_orders,
        'pending_orders': pending_orders,
        'total_revenue': total_revenue,
    }

    return render(request, 'orders/dashboard.html', context)


def add_order(request):
    if request.method == 'POST':
        form = FoodOrderForm(request.POST)

        if form.is_valid():
            order = form.save(commit=False)
            order.is_delivered = False
            order.save()
            return redirect('dashboard')
    else:
        form = FoodOrderForm()

    return render(request, 'orders/add_order.html', {'form': form})

def update_order_status(request, order_id):
    if request.method == 'POST':
        order = get_object_or_404(FoodOrder, id=order_id)
        order.is_delivered = not order.is_delivered
        order.save()

    return redirect('dashboard')
    
def delete_order(request, order_id):
    if request.method == 'POST':
        order = get_object_or_404(FoodOrder, id=order_id)
        order.delete()
    return redirect('dashboard')