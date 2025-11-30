from django.db import models


# Create your models here.
class Profile(models.Model):
    name = models.CharField(max_length=200, blank=True) # blank=True) olagi no form ki da na v che [this field is required]
    email = models.EmailField(max_length=200)
    password = models.CharField(max_length=200)