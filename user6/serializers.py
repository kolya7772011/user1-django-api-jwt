from rest_framework import serializers
from .models import User6Model

class User6Serilizer(serializers.ModelSerializer):
    class Meta:
        model = User6Model
        fields = ('id', 'vazifa_nomi', 'vazifa_tavsifi', 'topshirilgan_shaxs', 'muddat_sanasi', 'muhimlik_darajasi')
