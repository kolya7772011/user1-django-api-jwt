from rest_framework import serializers
from .models import User5Model

class User5Serilizer(serializers.ModelSerializer):
    class Meta:
        model = User5Model
        fields = ('id', 'isbn_raqami', 'muallif_ismi', 'nashriyot_nomi', 'nashr_yili', 'sahifalar_soni')
