from rest_framework import serializers
from .models import Product

class User4Serilizer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ('id', 'xodim_id', 'lavozim', 'maosh', 'ishga_olingan_sana', 'bolim_nomi')
