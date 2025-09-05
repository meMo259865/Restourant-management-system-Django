from django.shortcuts import render ,redirect
from orders.models import *
from .models import Customer

# Create your views here.
def display_cust(request):
    context={}
    context['customers']=Customer.objects.all()
    return render(request,'customer/display.html',context)

def cust_details(request, id):
    customer = Customer.objects.get(pk=id)
    orders = Order.objects.filter(customer_id=id)

    all_items = []
    order_map = {}
    order_counter = 1  

    for order in orders:
        if order.cust_id not in order_map:   # ← استبدلت id بـ cust_id
            order_map[order.cust_id] = order_counter
            order_counter += 1  

        items = OrderItem.objects.filter(order=order)
        for item in items:
            item.subtotal = item.quantity * item.item.price
            item.order_number = order_map[order.cust_id]  # ← برضو cust_id
            all_items.append(item)

    total = sum(item.subtotal for item in all_items)

    context = {
        "customer": customer,
        "orders": orders,
        "items": all_items,
        "total": total
    }

    return render(request, 'customer/customerdetails.html', context)

def delete_customer(request,id):
    Customer.objects.filter(id=id).delete()
    return redirect('display_cust')

def add_customer(request):
    if request.method=="POST":
        Customer.objects.create(name=request.POST['cust_name'],phone=request.POST['phone'])
        return redirect('display_cust')
    return render(request,'customer/add.html')

def edit_cust(request,id):
    customer=Customer.objects.get(id=id)
    context={'customer':customer}

    if request.method=="POST":
        customer.name=request.POST['cust_name']
        customer.phone=request.POST['phone']
        customer.save()


        orders = Order.objects.filter(customer=customer)
        for order in orders:
            order.cust_name = customer.name
            order.cust_phone = customer.phone
            order.save()


        return redirect('display_cust')
    return render(request,'customer/edit.html',context)
