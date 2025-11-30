from django.db import models

# Create your models here.
class profile(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(max_length=300)
    city = models.CharField(max_length=200)
    roll = models.ImageField()


# chy kala table jur aw hagi na bad bea table kai value add no haji da para ba (defults" value lagi ")
    state = models.CharField(max_length=200,default="pakistan")

# 1 - python manage.py makemigrations ->ofter creating the table
# 2 - python manage.py migrate  