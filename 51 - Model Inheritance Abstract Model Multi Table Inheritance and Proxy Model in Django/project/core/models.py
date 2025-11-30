# from django.db import models

# # Create your models here.

# # ------------------Abstract Model Inheritence----------------------------

# class BaseModel(models.Model):
#     name = models.CharField(max_length=100)
#     age = models.IntegerField()
#     join_date = models.DateField()
    
#     class Meta:
#         abstract = True
        
# class Student(BaseModel):
#     fees = models.IntegerField()
    
    
# class Teacher(BaseModel):
#     salary = models.CharField()
    
    
# class Worker(BaseModel):
#     payment = models.IntegerField()
#     join_date = models.DateTimeField()
    
    
    
# ------- Multi    Table inherience --------------

# class ExamCenter(models.Model):
#     center_name = models.CharField(max_length=100)
#     city_name = models.CharField(max_length=100)
    
    
# class Condidate(ExamCenter):
#     name = models.CharField(max_length=100)
#     city = models.CharField(max_length=100)
    
    
    
    
    
    
    
    
    
    
    
# =========================

from django.db import models

class Student(models.Model):
    name =  models.CharField(max_length=100)
    roll = models.IntegerField(unique=True,null=False)
    city = models.CharField(max_length=200)
    marks = models.IntegerField()
    pass_date = models.DateField()
    