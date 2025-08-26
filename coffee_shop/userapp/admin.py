from django.contrib import admin
from.models import farmer_reg,farmer_upload,cart_tbl,wholesaler_reg

# Register your models here.
admin.site.register(farmer_reg),
admin.site.register(wholesaler_reg),
admin.site.register(farmer_upload),
admin.site.register(cart_tbl),
