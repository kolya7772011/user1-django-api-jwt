from django.contrib import admin
from .models import AdvancedModel

class AdvancedAdmin(admin.ModelAdmin):
    list_display = ('id', 'mahsulot_kodi', 'birlik_narxi', 'chegirma_foizi', 'ombor_joyi', 'zaxira_miqdori')

admin.site.register(AdvancedModel, AdvancedAdmin)
