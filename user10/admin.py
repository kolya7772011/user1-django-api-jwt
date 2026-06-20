from django.contrib import admin
from .models import User10Model

class User10Admin(admin.ModelAdmin):
    list_display = ('id', 'davlat_raqami', 'avtomobil_brendi', 'model_yili', 'yoqilg_turi', 'joriy_bosgan_km')

admin.site.register(User10Model, User10Admin)
