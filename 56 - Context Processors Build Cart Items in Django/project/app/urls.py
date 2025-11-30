from django.urls import path

from . import views as vs

urlpatterns = [
    path('',vs.home,name='home'),
    path('pro',vs.product,name='product'),
    path('con',vs.contact,name='contact'),
]
