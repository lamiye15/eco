from django.urls import path,include

urlpatterns = [
   
    path('', include('shop.urls')),
    path('customer/', include('customer.urls')),
    path('payment/', include('payment.urls')),
]
