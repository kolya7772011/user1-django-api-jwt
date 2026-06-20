from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'xodim_id', 'lavozim', 'maosh', 'ishga_olingan_sana', 'bolim_nomi')

admin.site.register(Product, ProductAdmin)
