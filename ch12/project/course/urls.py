from django.urls import path
from course.views import django, index


urlpatterns = [
    path('dj/',django),
    path('index/',index),
]
