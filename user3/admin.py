from django.contrib import admin
from .models import Order

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'buyurtma_raqami', 'umumiy_summa', 'buyurtma_sanasi', 'yetkazish_manzili', 'tolov_usuli')

admin.site.register(Order, OrderAdmin)
