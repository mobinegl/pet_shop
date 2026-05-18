from django.contrib import admin

# Register your models here.
# shop/admin.py
from django.contrib import admin
from .models import Category, Product
from .models import Shopping_cart, CartItem

admin.site.register(Shopping_cart)
admin.site.register(CartItem)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock', 'available', 'category')
    list_filter = ('available', 'category')
    search_fields = ('name', 'description')

