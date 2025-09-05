from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render , redirect
from menu.models import Item
from customer.models import Customer
from .models import *

# Create your views here.
def create_order(request):
    if request.method=="POST":
        name = request.POST['cust_name']
        phone = request.POST['phone']

        customer, created = Customer.objects.get_or_create(name=name, phone=phone)

        Order.objects.create(cust_name=name,cust_phone=phone,customer=customer)
        return redirect('choose_items')
    return render(request,'orders/orders.html')

def choose_items(request):
    context={}
    context['dishes']=Item.objects.all()

    last_order = Order.objects.last()
    context["cust_id"] = last_order.cust_id if last_order else None
    return render(request,'orders/orderitems.html',context)

def save_order_items(request):  
    if request.method == "POST":
        cust_id = request.POST.get("cust_id")
        order = Order.objects.get(pk=cust_id)

        for key, value in request.POST.items():
            if key.startswith("items[") and value.isdigit() and int(value) > 0:  
                item_id = key.replace("items[", "").replace("]", "")
                OrderItem.objects.create(
                    order=order,
                    item_id=item_id,
                    quantity=int(value)
                )

        return redirect("order_details",cust_id=order.cust_id)  
    
def order_details(request,cust_id):
    order = Order.objects.get(pk=cust_id) 
    details = OrderItem.objects.filter(order_id=cust_id) 
    for item in details:
        item.subtotal = item.quantity * item.item.price

   
    total = sum(item.subtotal for item in details)
    context = {
        "order": order,
        "details": details,
        'total': total,
    }
    return render(request, 'orders/orderdetails.html', context)

def update_order(request,order_id):
    order=Order.objects.get(cust_id=order_id)
    context={'order':order}
    if request.method=='POST':
        order.cust_name=request.POST['cust_name']
        order.cust_phone=request.POST['phone']
        order.save()

        if order.customer:  # لو موجود Customer مرتبط
            order.customer.name = request.POST['cust_name']
            order.customer.phone = request.POST['phone']
            order.customer.save()

        OrderItem.objects.filter(order_id=order_id).delete()
        return redirect('choose_items')
    return render(request,'orders/update.html',context)

def delete_order(request,order_id):
    OrderItem.objects.filter(order_id=order_id).delete()
    Order.objects.filter(cust_id=order_id).delete()
    return redirect('create_order')