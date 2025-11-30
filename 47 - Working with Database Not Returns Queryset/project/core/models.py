from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=323)
    roll = models.IntegerField(unique=True,null=False)
    city = models.CharField(max_length=202)
    marks = models.IntegerField(unique=True,null=False)
    pass_date = models.DateField(auto_now_add=True)
