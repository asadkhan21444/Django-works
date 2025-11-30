from django.urls import path

from student.views import registration, address

urlpatterns = [
    path('reg/',registration,name='registration'),
    path('add/', address, name='address'),
]
