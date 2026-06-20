from rest_framework.generics import (ListAPIView,RetrieveAPIView,
UpdateAPIView,CreateAPIView,DestroyAPIView,ListCreateAPIView,
RetrieveUpdateAPIView,RetrieveDestroyAPIView,RetrieveUpdateDestroyAPIView)
from .models import Order
from .serializers import User3Serilizer


class userAllView(ListAPIView):
    queryset = Order.objects.all()
    serializer_class =  User3Serilizer


class userDetailView(RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class =  User3Serilizer


class userUpdateView(UpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer


class userCreateView(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer


class userDeleteView(DestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer

class userAllCreateView(ListCreateAPIView):
     queryset = Order.objects.all()
     serializer_class = User3Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
      queryset = Order.objects.all()
      serializer_class = User3Serilizer
