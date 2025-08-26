from django.db import models
from userapp.models import farmer_upload

# Create your models here.
class retailer_reg(models.Model):
    name=models.CharField(max_length=50)
    mobilenumber=models.IntegerField()
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=16)
    cpassword=models.CharField(max_length=16)

class recart_tbl(models.Model):
    re_customer = models.ForeignKey(retailer_reg, on_delete=models.CASCADE)
    re_product = models.ForeignKey(farmer_upload, on_delete=models.CASCADE)
    quandity = models.IntegerField(default=1)
    # other fields...


class retailer_Cart_Order(models.Model):
    cproduct = models.ForeignKey(farmer_upload, on_delete=models.CASCADE, null=True, blank=True)  # Product is optional
    customer = models.ForeignKey(retailer_reg, on_delete=models.CASCADE)
    razorpay_order_id = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)