from django.urls import path
from.import views
urlpatterns =[
    path('',views.index),
    path('about',views.about),
    path('signupbtn',views.signin_btn),
    path('farmer_reg',views.farmerreg),
    path('login',views.login),
    path('retailer',views.retailerreg),
    path('upload',views.upload),
    path('product',views.product_list),
    path('delete',views.delete_product),
    path('edit',views.edit_product),
    path('update',views.update),
    path('cart',views.cart),
    path('cartview',views.cartview),
    path('cartdelete', views.cartdelete),
    path('farmerhome',views.farmerhome),
    path('whosale_data',views.wholesaler_home),
    path('whole_data',views.whole_data),
    path('more',views.more),
    path('create_order/<int:product_id>/', views.create_order, name='create_order'),
    path('create_cart_order/', views.create_cart_order, name='create_cart_order'),
    path('review',views.review),
  
    
   
]
