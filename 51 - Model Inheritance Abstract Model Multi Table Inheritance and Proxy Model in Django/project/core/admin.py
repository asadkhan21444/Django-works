# from django.contrib import admin
# from core.models import Student, Teacher, Worker
# from core.models import ExamCenter, Condidate
# Register your models here.
# @admin.register(Student)
# class StudentAdmin(admin.ModelAdmin):
#     list_display =["id","name","age","fees"]
    
# @admin.register(Teacher)   
# class TeacherAdmin(admin.ModelAdmin):
#     list_display =["id","name","age","salary","join_date"]
    
# @admin.register(Worker)  
# class WorkerAdmin(admin.ModelAdmin):
#     list_display =["id","name","age","payment","join_date"]
    
    
    
    
# ------- Multi    Table inherience --------------

# @admin.register(ExamCenter)
# class ExamCenterAdmin(admin.ModelAdmin):
#     list_display = ["id","center_name","city_name"]
    
    
    
# @admin.register(Condidate)
# class CondidateAdmin(admin.ModelAdmin):
#     list_display = ["id","name","city","center_name","city_name"]







# ================== Model Manager in Django ========================

from django.contrib import admin
from core.models import Student


@admin.register(Student)

class StudentAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "roll", "city", "marks", "pass_date"]
