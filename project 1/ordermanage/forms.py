from django.forms import ModelForm
from .models import *

class customer_form(ModelForm):

    class Meta:
        model=customer
        fields="__all__"

        