from django.urls import path
from . import views
from django.views.generic.base import TemplateView


urlpatterns = [
    path('contact/',views.StudentForm.as_view(),name="StudentForm"),
    path('thank/',TemplateView.as_view(template_name="app/thank.html"),name="thank"),
    path('register/',views.StudentFormView.as_view(),name="register"),
]
