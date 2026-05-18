from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL




class Order(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    state = models.CharField(max_length=100,blank=True, null=True)

    full_name = models.CharField(max_length=200,blank=True, null=True)
    phone = models.CharField(max_length=20,blank=True, null=True)

    address = models.TextField()

    city = models.CharField(max_length=100,blank=True, null=True)

    zip_code = models.CharField(max_length=20,blank=True, null=True)

    notes = models.TextField(blank=True, null=True,)

    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    paid = models.BooleanField(default=False)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name= "سفارش"
        verbose_name_plural = "سفارش ها"