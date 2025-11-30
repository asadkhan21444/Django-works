from django.urls import path
from app.views import home, index

urlpatterns = [
    path('home/',home),
    path('index/',index),
]
