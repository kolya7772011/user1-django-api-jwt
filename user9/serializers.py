from rest_framework import serializers
from .models import User9Model

class User9Serilizer(serializers.ModelSerializer):
    class Meta:
        model = User9Model
        fields = ('id', 'tranzaksiya_id', 'tolangan_summa', 'tolov_sanasi', 'tolov_holati', 'valyuta_turi')
