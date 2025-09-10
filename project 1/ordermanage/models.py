from django.db import models


class customer(models.Model):

    customer_name=models.CharField(max_length=200,null=True)
    customer_since=models.DateField(null=True)

def __str__(self):

    return self.customer_name

# Create your models here.

# Create your models here.
