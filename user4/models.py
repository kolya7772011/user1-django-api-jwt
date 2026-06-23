from django.db import models

class Product(models.Model):
    xodim_id = models.CharField(max_length=50, unique=True)
    lavozim = models.CharField(max_length=100)
    maosh = models.DecimalField(max_digits=10, decimal_places=2)
    ishga_olingan_sana = models.DateField()
    bolim_nomi = models.CharField(max_length=100)
def __str__(self):
    return self.xodim_id

class Meta:
    db_table = "Product"