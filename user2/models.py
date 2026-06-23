from django.db import models

class AdvancedModel(models.Model):
    mahsulot_kodi = models.CharField(max_length=50, unique=True)
    birlik_narxi = models.DecimalField(max_digits=10, decimal_places=2)
    chegirma_foizi = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    ombor_joyi = models.CharField(max_length=100)
    zaxira_miqdori = models.IntegerField(default=0)

def __str__(self):
    return self.mahsulot_kodi

class Meta:
    db_table = "AdvancedModel"