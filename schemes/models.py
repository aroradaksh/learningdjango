from django.db import models

# Create your models here.

class Scheme(models.Model):
 name = models.CharField(max_length=200)
 category = models.CharField(max_length=100) 
 risk = models.CharField(max_length=50)
 recommendation = models.CharField(max_length=50)
 returns_1yr = models.FloatField()

 def __str__(self):
     return self.name