from django.db import models

class User8Model(models.Model):
    sharh_matni = models.TextField()
    sharhlovchi_ismi = models.CharField(max_length=100)
    baho = models.IntegerField()
    sharh_sanasi = models.DateField(auto_now_add=True)
    tasdiqlangan = models.BooleanField(default=False)


def __str__(self):
    return self.sharhlovchi_ismi

class Meta:
    db_table = "User8Model"