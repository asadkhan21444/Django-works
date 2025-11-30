from django.urls import path
from app1.views import django, index



urlpatterns = [
    path('dj/',django),
    path('index/',index),
]
