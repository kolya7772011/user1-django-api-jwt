from django.db import models

class User1Model(models.Model):
    talaba_id = models.CharField(max_length=50, unique=True)
    ism = models.CharField(max_length=100)
    familiya = models.CharField(max_length=100)
    ball = models.DecimalField(max_digits=4, decimal_places=2)
    qabul_sanasi = models.DateField()

def __str__(self):
    return self.ism

class Meta:
    db_table = "User1Model"