from django.contrib import admin
from .models import User1Model

class User1Admin(admin.ModelAdmin):
    list_display = ('id', 'talaba_id', 'ism', 'familiya', 'ball', 'qabul_sanasi')

admin.site.register(User1Model, User1Admin)
