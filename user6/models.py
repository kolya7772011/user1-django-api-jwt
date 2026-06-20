from django.db import models

class User6Model(models.Model):
    vazifa_nomi = models.CharField(max_length=200)
    vazifa_tavsifi = models.TextField(blank=True)
    topshirilgan_shaxs = models.CharField(max_length=100)
    muddat_sanasi = models.DateField()
    muhimlik_darajasi = models.CharField(max_length=20)
