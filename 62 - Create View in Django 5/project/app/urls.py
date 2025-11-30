from django.urls import path
from . import views as v
from django.views.generic.base import TemplateView


urlpatterns = [
    path('',v.StudentCreateView.as_view(),name="StudentCreateView"),
    path('thank/',TemplateView.as_view(template_name='app/thank.html'),name="thank"),
    path('thank/',TemplateView.as_view(template_name='app/thank.html'),name="thank"),
]
