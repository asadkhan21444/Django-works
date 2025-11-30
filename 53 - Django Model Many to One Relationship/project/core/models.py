from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Post(models.Model):
    # user = models.ForeignKey(User,on_delete=models.CASCADE)  # -> deky ba duara delete kai kigy psot hum user hium
    user = models.ForeignKey(User,on_delete=models.PROTECT)  #-> user ba na delete kai ronbi post delete she
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)  #-> user ba delete kai hu post na delete kigy
    title = models.CharField(max_length=100)
    

