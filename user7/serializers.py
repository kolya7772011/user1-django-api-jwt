from rest_framework import serializers
from .models import User7Model

class User7Serilizer(serializers.ModelSerializer):
    class Meta:
        model = User7Model
        fields = ('id', 'tadbir_nomi', 'tadbir_sanasi', 'joylashuv', 'maksimal_ishtirokchilar', 'chipta_narxi')
