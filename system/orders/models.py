from django.db import models
from customer.models import Customer

# Create your models here.
class Order (models.Model):
    cust_id=models.AutoField(primary_key=True)
    cust_name=models.CharField(max_length=100)
    cust_phone=models.CharField(max_length=11)
    created_at=models.DateTimeField(auto_now_add=True)
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE,null=True, blank=True)

class OrderItem (models.Model):
     order = models.ForeignKey(Order, on_delete=models.CASCADE)
     item = models.ForeignKey("menu.Item", on_delete=models.CASCADE)
     quantity=models.IntegerField()