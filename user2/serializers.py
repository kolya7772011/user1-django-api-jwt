from rest_framework import serializers
from .models import AdvancedModel

class User2Serilizer(serializers.ModelSerializer):
    class Meta:
        model = AdvancedModel
        fields = ('id', 'mahsulot_kodi', 'birlik_narxi', 'chegirma_foizi', 'ombor_joyi', 'zaxira_miqdori')
