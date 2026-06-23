from django.db import models

class User10Model(models.Model):
    davlat_raqami = models.CharField(max_length=20, unique=True)
    avtomobil_brendi = models.CharField(max_length=100)
    model_yili = models.IntegerField()
    yoqilg_turi = models.CharField(max_length=20)
    joriy_bosgan_km = models.IntegerField(default=0)

def __str__(self):
    return self.davlat_raqami

class Meta:
    db_table = "User10Model"