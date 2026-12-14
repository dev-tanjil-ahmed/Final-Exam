from django.urls import path
from .views import product_list, product_create, product_update, product_delete, stock_movement, movement_list
urlpatterns = [
    path('', product_list, name='product_list'),
    path('product/add/', product_create, name='product_create'),
    path('product/edit/<int:id>/', product_update, name='product_update'),
    path('product/delete/<int:id>/', product_delete, name='product_delete'),
    path('stock/', stock_movement, name='stock_movement'),
    path('movements/', movement_list, name='movement_list'),
]
