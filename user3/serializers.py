from rest_framework import serializers
from .models import Order

class User3Serilizer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ('id', 'buyurtma_raqami', 'umumiy_summa', 'buyurtma_sanasi', 'yetkazish_manzili', 'tolov_usuli')
