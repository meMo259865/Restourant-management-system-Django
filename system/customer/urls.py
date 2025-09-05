from django.urls import path
from .views import *

urlpatterns = [
    path('',display_cust,name='display_cust'),
    path('Info/<int:id>/',cust_details,name='cust_details'),
    path('Delete/<int:id>/',delete_customer,name='delete_customer'),
    path('Add/',add_customer,name='add_customer'),
    path('Edit/<int:id>/',edit_cust,name='edit_cust'),

]