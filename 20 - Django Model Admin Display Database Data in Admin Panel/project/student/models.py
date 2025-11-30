from django.db import models

# Create your models here.
class Profile(models.Model):
    name = models.CharField(max_length=100)
    roll = models.IntegerField()
    email = models.EmailField(max_length=200)
    city = models.CharField(max_length=300)

    # def __str__(self):
    #     return str(self.name)
    

class Result(models.Model):
    stu_class = models.CharField(max_length=200)
    marks = models.IntegerField()


    # def __str__(self):
    #     return str(self.stu_class)