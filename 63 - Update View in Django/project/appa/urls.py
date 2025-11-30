from django.urls import path
from django.views.generic.base import  TemplateView
from . import views as v

urlpatterns = [
    path('thank/',TemplateView.as_view(template_name='appa/thank.html'),name="thank"),
    path('sup/<int:pk>',v.StudentUpdateView.as_view(),name="StudentUpdateView")
]
