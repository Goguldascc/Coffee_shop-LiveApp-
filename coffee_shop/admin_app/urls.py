
from django.urls import path
from .import views

urlpatterns = [
    path('Dashbord',views.Dashbord),
    path('wholesalers',views.wholesalers),
    path('farmer',views.adminfrm),
    path('admin_pro',views.admin_pro),
    path('pro_delete',views.admin_pro_delete),
    path('retailers',views.admin_retailer), 
    path('feedback',views.feed_backs),
    path('feedback_view', views.view_all_feedback),
    path('sale', views.sale_list)
    
]