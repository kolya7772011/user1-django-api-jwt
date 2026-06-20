from django.db import models

class Order(models.Model):
    buyurtma_raqami = models.CharField(max_length=50, unique=True)
    umumiy_summa = models.DecimalField(max_digits=12, decimal_places=2)
    buyurtma_sanasi = models.DateTimeField(auto_now_add=True)
    yetkazish_manzili = models.TextField()
    tolov_usuli = models.CharField(max_length=50)
