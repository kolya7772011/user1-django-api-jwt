from django.db import models

class User9Model(models.Model):
    tranzaksiya_id = models.CharField(max_length=50, unique=True)
    tolangan_summa = models.DecimalField(max_digits=12, decimal_places=2)
    tolov_sanasi = models.DateTimeField(auto_now_add=True)
    tolov_holati = models.CharField(max_length=20)
    valyuta_turi = models.CharField(max_length=10)
