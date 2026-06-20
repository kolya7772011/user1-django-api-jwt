from django.contrib import admin
from .models import User8Model

class User8Admin(admin.ModelAdmin):
    list_display = ('id', 'sharh_matni', 'sharhlovchi_ismi', 'baho', 'sharh_sanasi', 'tasdiqlangan')

admin.site.register(User8Model, User8Admin)
