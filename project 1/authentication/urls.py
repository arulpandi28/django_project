from django.urls import path
from .views import *

urlpatterns = [
    path('',loginpage,name='loginpage'),
    path('logout/',logoutuser,name='logout'),
    path('signup/',signup),

]   