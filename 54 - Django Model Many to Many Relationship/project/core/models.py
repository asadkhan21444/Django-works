from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Songs(models.Model):
    user = models.ManyToManyField(User)
    title = models.CharField(max_length=200)
    