from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll = models.IntegerField(unique=True,null=False)
    city = models.CharField(max_length=100)
    marks = models.IntegerField(unique=True,null=False)
    pass_date = models.DateField()
    admission_date = models.DateTimeField()