from django.db import models

class product(models.Model):

    Product_name=models.CharField(max_length=200,null=True)
    Product_code=models.CharField(max_length=200,null=True)
    price=models.FloatField(default=0)
    gst=models.FloatField(default=0)
    food_product=models.BooleanField(default=False)

    def __str__(self):
        
        return self.Product_name+" "+self.Product_code
