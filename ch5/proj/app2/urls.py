from django.urls import path
from app2.views import index, home

urlpatterns = [
    path('index/',index),
    path('home/',home),

]
