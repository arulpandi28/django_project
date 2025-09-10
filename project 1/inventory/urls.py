from django.urls import path
from .views import *

urlpatterns = [
    path('all/', all),
    path('homepage/',home),
    path('aboutpage/',about),
    path('contactpage/',contact),
    path('servicepage/',service),
    path('product/add/',productadd),
    path('product/',allproduct),
    path('product/delete/<int:id>',deleteproducts,name='products_delete'),
    path('product/updated/<int:id>',productupdate,name='products_update'),

]
