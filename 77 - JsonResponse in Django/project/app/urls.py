
from django.urls import path
from app.views import home_view, MyHomeView

urlpatterns = [
    path('', home_view, name="home"),
    path('product/', MyHomeView.as_view(), name="product"),
]
