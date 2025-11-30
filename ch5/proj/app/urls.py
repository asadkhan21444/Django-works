from django.urls import path
from app.views import learn_django,learn_api

urlpatterns = [
    path('dj/',learn_django),
    path('api/',learn_api),
]
