from django.urls import path
from course.views import django,python

urlpatterns = [
    path('dj/',django),
    path('py/',python),
]
