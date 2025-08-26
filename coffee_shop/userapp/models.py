from django.db import models

# Create your models here.
class farmer_reg(models.Model):
    name=models.CharField(max_length=50)
    mobilenumber=models.IntegerField()
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=16)
    cpassword=models.CharField(max_length=16)

class wholesaler_reg(models.Model):
    r_name=models.CharField(max_length=50)
    r_mobilenumber=models.IntegerField()
    r_email=models.EmailField(unique=True)
    r_password=models.CharField(max_length=16)
    r_cpassword=models.CharField(max_length=16)

class farmer_upload(models.Model):
    farmer_name=models.CharField(max_length=25)
    farmer_email =models.EmailField()
    farmer_mobile=models.IntegerField()
    farmer_location=models.CharField(max_length=250)
    product_name=models.CharField(max_length=50)
    product_price=models.IntegerField()
    product_img=models.FileField(upload_to='pic')
    product_description=models.TextField()
    qty=models.IntegerField()
    
    
class cart_tbl (models.Model):
    product=models.ForeignKey(farmer_upload,on_delete=models.CASCADE)
    customer=models.ForeignKey(wholesaler_reg,on_delete=models.CASCADE)
    quandity=models.PositiveIntegerField(default=1)

class Order(models.Model):
    product = models.ForeignKey(farmer_upload, on_delete=models.CASCADE)
    razorpay_order_id = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)
    quantity = models.IntegerField(default=1)  # Add this field


class Cart_Order(models.Model):
    product = models.ForeignKey(farmer_upload, on_delete=models.CASCADE, null=True, blank=True)  # Product is optional
    customer = models.ForeignKey(wholesaler_reg, on_delete=models.CASCADE)
    razorpay_order_id = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)















