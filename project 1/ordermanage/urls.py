from django.urls import path
from .views import *

urlpatterns = [
    path('customer/add/',customeradd),
    path('customer/all/',customerall),
    path('customer/delete/<int:id>',customerdelete,name='customer_delete'),
    path('customer/update/<int:id>',customerupdate,name='customer_update'),
]