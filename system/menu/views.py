from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from .models import Item

def display_menu(request):
    context={}
    context['dishes']=Item.objects.all()
    return render(request,'menu/menu.html',context)


def add_item(request):
    if request.method=="POST":
        Item.objects.create(dish_name=request.POST['dish_name'],price=request.POST['price'],dish_description=request.POST['description'],dish_img=request.FILES['img'])
        return  HttpResponseRedirect('/Menu/')
    return render(request,'menu/add.html')

def edit_item(request,dish_name):
    dish=Item.objects.get(dish_name=dish_name)
    if request.method=='POST':
        dish.dish_name=request.POST['dish_name']
        dish.price=request.POST['price']
        dish.dish_description=request.POST['description']
        if request.FILES.get('img'):
            dish.dish_img=request.FILES['img']
        dish.save()
        return  HttpResponseRedirect('/Menu/')
    return render(request,'menu/edit.html',{'dish':dish})

def delete_item(request,dish_id):
    Item.objects.filter(dish_id=dish_id).delete()
    return  HttpResponseRedirect('/Menu/')
