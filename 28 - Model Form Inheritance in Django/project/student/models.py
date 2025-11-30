from django.db import models

# Create your models here.
class Profile(models.Model):
    student_name = models.CharField(max_length=200)
    teacher_name = models.CharField(max_length=300)
    email = models.EmailField(max_length=200)
    password = models.CharField(max_length=200)