from django.urls import path

from . import views as v

urlpatterns = [
    path('<int:pk>/',v.SingleStudent.as_view(),name="SingleStudent"),
]
