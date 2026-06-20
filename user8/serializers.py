from rest_framework import serializers
from .models import User8Model

class User8Serilizer(serializers.ModelSerializer):
    class Meta:
        model = User8Model
        fields = ('id', 'sharh_matni', 'sharhlovchi_ismi', 'baho', 'sharh_sanasi', 'tasdiqlangan')
