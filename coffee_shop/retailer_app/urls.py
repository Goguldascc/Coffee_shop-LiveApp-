from django.urls import path
from.import views
urlpatterns =[
    path('signup',views.retailer_signup),
    path('retailerhome',views.retailer_data),
    path('repro',views.pro),
    path('addcart',views.re_addcart),
    path('retailer_order/<int:product_id>/', views.retailer_order, name='retailer_order'),
    path('payment_success/',views.payment_success, name='payment_success'),
    path('create_recart_order/', views.create_recart_order, name='create_recart_order'),
    path('re_cartview',views.re_cartview),
    path ('recart_delete',views.re_cartdelete)

]