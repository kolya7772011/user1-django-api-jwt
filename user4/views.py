from rest_framework.generics import (ListAPIView,RetrieveAPIView,
UpdateAPIView,CreateAPIView,DestroyAPIView,ListCreateAPIView,
RetrieveUpdateAPIView,RetrieveDestroyAPIView,RetrieveUpdateDestroyAPIView)
from .models import Product
from .serializers import User4Serilizer


class userAllView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class =  User4Serilizer


class userDetailView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class =  User4Serilizer


class userUpdateView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer


class userCreateView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer


class userDeleteView(DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer

class userAllCreateView(ListCreateAPIView):
     queryset = Product.objects.all()
     serializer_class = User4Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
      queryset = Product.objects.all()
      serializer_class = User4Serilizer
