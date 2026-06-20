from rest_framework import serializers
from .models import User10Model

class User10Serilizer(serializers.ModelSerializer):
    class Meta:
        model = User10Model
        fields = ('id', 'davlat_raqami', 'avtomobil_brendi', 'model_yili', 'yoqilg_turi', 'joriy_bosgan_km')
