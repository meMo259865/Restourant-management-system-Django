from django.urls import path
from .views import *

urlpatterns = [
    path('',display_menu,name='menu'),
    path('Add/',add_item,name='add'),
    path('Edit/<str:dish_name>/',edit_item,name='edit'),
    path('Delete/<int:dish_id>',delete_item,name='delete')
]
