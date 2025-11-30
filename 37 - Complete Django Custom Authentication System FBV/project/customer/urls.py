from django.urls import path
from . import views as view

urlpatterns = [
    path('customer_dashboard/',view.customer_dashboard_view,name='customer_dashboard'),
    path('password_change/',view.password_change_view,name='password_change'),
]
