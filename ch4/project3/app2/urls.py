# urls of app2

from django.urls import path
from app2.views import employee

urlpatterns = [
    path('emp/',employee, {'status':'InshaAllah Allah b oky'})
]




