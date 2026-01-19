from django.db import models

# Create your models here.
class place(models.Model):
    name=models.CharField(max_length=150)
    desc=models.TextField()
    img=models.ImageField(upload_to='pics')

def __str__(self):
        return self.name


class Team(models.Model):
      name=models.CharField(max_length=150)
      desc=models.TextField()
      img=models.ImageField(upload_to='pics')


def _str_(self):
      return self.name      


    # pip install pillow
    # makemigrations
    # migrations
    # runserver

    #create username and password for admin panel




