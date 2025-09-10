from django.shortcuts import render ,redirect
from django.http import HttpResponse
from .form import *
from .models import *


def all(request):

    return HttpResponse("this inventory product")

def home(request):

    data={

        'Name':"arul pandi",
        "age":27,
        "city":"trichy",
        "study":["python","sql","django"]

    }

    return render(request,'home.html',data)

def about(request):

    return render(request,'about.html')

def contact(request):

    return render(request,'contact.html')

def service(request):

    return render(request,'service.html')

def productadd(request):

    context={
        'Product_form': product_form()  
    }

    if request.method == "POST":

        get_value=product_form(request.POST)

        if get_value.is_valid():

            get_value.save()

    return render(request,'productadd.html',context)

def allproduct(request):

    context={
        'allproducts':product.objects.all
    }

    return render(request,'product.html',context)

def deleteproducts(request,id):
    
    select_product=product.objects.get(id=id)
    select_product.delete()

    return redirect('/inventory/product/')

def productupdate(request,id):

    selected_product=product.objects.get(id=id)

    context={
        'Product_form':product_form(instance=selected_product)
    }

    if request.method == "POST":

        updated_value=product_form(request.POST,instance=selected_product)

        if updated_value.is_valid():   
            updated_value.save()

            return redirect('/inventory/product/')
    return render(request,'productadd.html',context)
            




    

# Create your views here.
