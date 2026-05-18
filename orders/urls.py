from django.urls import path

from shop.urls import app_name
from . import views
app_name = 'orders'
urlpatterns = [
    path("checkout/", views.checkout, name="checkout"),
]