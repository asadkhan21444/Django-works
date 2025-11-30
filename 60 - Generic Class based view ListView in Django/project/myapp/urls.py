from django.urls import path
from . import views as veiw


urlpatterns = [
    path('',veiw.AllStudentView.as_view(),name="AllStudentView"),
    path('student/',veiw.StudentListViews.as_view(),name="StudentListViews"),
    path('student2/',veiw.StudentListViews2.as_view(),name="StudentListViews2"),
]
