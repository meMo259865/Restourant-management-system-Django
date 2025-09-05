from django.urls import path
from .views import *

urlpatterns = [
    path('',create_order,name='create_order'),
    path('Choose/',choose_items,name='choose_items'),
    path('Details/<int:cust_id>/',order_details,name='order_details'),
    path('Save/', save_order_items, name="save_order_items"),
    path('Update/<int:order_id>/', update_order, name="update_order"),
    path('Delete/<int:order_id>/', delete_order, name="delete_order"),
]