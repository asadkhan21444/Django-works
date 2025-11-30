from django.urls import path
from app.views import base, home


urlpatterns = [
    path('base/', base),
    path('home/',home),
]
