from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Page(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    pname = models.CharField('Page name',max_length=200)
    pcat = models.CharField('Page Categry',max_length=200)
    ppushlish = models.DateField('page publish')


class Post(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    title = models.CharField("Post title",max_length=200)
    postcat = models.CharField("Post categry",max_length=200)
    post_pushlish = models.DateField('post publish')


class Song(models.Model):
    user = models.ManyToManyField(User)
    song_title = models.CharField("Song title",max_length=200)
    duration = models.IntegerField("Song Duration")

    def written_by(self):
        return ",".join([str(p) for p in self.user.all()])
