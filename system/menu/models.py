from django.db import models

# Create your models here.

class Item (models.Model):
    dish_id=models.AutoField(primary_key=True)
    dish_name=models.CharField(max_length=500) 
    price=models.DecimalField(max_digits=10,decimal_places=2)
    dish_description=models.CharField(max_length=500)
    dish_img=models.ImageField(upload_to='dish/images')

