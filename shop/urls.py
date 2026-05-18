# shop/urls.py
from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [

    path('category/<int:category_id>/', views.product_list, name='product_list_by_category'),  # اگر slug اضافه کردید
    path('product/<int:pk>/', views.product_detail, name='product_detail'),  # یا path('product/<slug:slug>/', ...)
    path('shopping_cart/', views.shopping_cart, name='shopping_cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('product_list/', views.product_list, name='product_list'),
    path('cart/increase/<int:product_id>/', views.increase_quantity, name='increase_quantity'),
    path('cart/decrease/<int:product_id>/', views.decrease_quantity, name='decrease_quantity'),

]
