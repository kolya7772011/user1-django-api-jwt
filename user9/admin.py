from django.contrib import admin
from .models import User9Model

class User9Admin(admin.ModelAdmin):
    list_display = ('id', 'tranzaksiya_id', 'tolangan_summa', 'tolov_sanasi', 'tolov_holati', 'valyuta_turi')

admin.site.register(User9Model, User9Admin)
