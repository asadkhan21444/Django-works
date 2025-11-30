from django.urls import path
from . import views as v

urlpatterns = [
    path('seller_dashboard',v.seller_dashboard,name='seller_dashboard'),
]
