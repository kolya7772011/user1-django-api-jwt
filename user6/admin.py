from django.contrib import admin
from .models import User6Model

class User6Admin(admin.ModelAdmin):
    list_display = ('id', 'vazifa_nomi', 'vazifa_tavsifi', 'topshirilgan_shaxs', 'muddat_sanasi', 'muhimlik_darajasi')

admin.site.register(User6Model, User6Admin)
