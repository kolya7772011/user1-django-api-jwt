from rest_framework.generics import (ListAPIView,RetrieveAPIView,
UpdateAPIView,CreateAPIView,DestroyAPIView,ListCreateAPIView,
RetrieveUpdateAPIView,RetrieveDestroyAPIView,RetrieveUpdateDestroyAPIView)
from .models import AdvancedModel
from .serializers import User2Serilizer


class userAllView(ListAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class =  User2Serilizer


class userDetailView(RetrieveAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class =  User2Serilizer


class userUpdateView(UpdateAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer


class userCreateView(CreateAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer


class userDeleteView(DestroyAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer

class userAllCreateView(ListCreateAPIView):
     queryset = AdvancedModel.objects.all()
     serializer_class = User2Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
      queryset = AdvancedModel.objects.all()
      serializer_class = User2Serilizer
