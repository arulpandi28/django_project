from django.shortcuts import render,redirect
from .models import *
from .forms import *

def customeradd(request):

    context={
        "customer_form":customer_form()
    }

    if request.method == 'POST':
        get_data=customer_form(request.POST)
        if get_data.is_valid():
            get_data.save()

    return render(request,"customeradd.html",context)

def customerall(request):

    context={
        "allcustomer": customer.objects.all()
    }

    return render(request,'customerall.html',context)

def customerdelete(request,id):

    select_order=customer.objects.get(id=id)
    select_order.delete()
    return redirect('/customer/customer/add/')

def customerupdate(request,id):

    select_order=customer.objects.get(id=id)

    context={
        'customer_form':customer_form(instance=select_order)
    }

    if request.method == "POST":
        Customer_form=customer_form(request.POST,instance=select_order)
        if Customer_form.is_valid():
            Customer_form.save()
        return redirect('/customer/customer/all/')

    return render(request,'customeradd.html',context)


    





# Create your views here.
