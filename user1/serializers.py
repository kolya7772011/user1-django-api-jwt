from rest_framework import serializers
from .models import User1Model

class User1Serilizer(serializers.ModelSerializer):
    class Meta:
        model = User1Model
        fields = ('id', 'talaba_id', 'ism', 'familiya', 'ball', 'qabul_sanasi')
