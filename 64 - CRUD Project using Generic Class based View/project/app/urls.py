from django.urls import path
from . import views as vs

urlpatterns = [
    path('create/',vs.StudentCreateView.as_view(),name="student"),
    path('list/',vs.StudentListView.as_view(),name="list"),
    
]
