from rest_framework.generics import (ListAPIView,RetrieveAPIView,
UpdateAPIView,CreateAPIView,DestroyAPIView,ListCreateAPIView,
RetrieveUpdateAPIView,RetrieveDestroyAPIView,RetrieveUpdateDestroyAPIView)
from .models import AdvancedModel
from .serializers import User2Serilizer
from rest_framework.permissions import IsAuthenticated

class userAllView(ListAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class =  User2Serilizer
    permission_classes = [IsAuthenticated]


class userDetailView(RetrieveAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class =  User2Serilizer
    permission_classes = [IsAuthenticated]


class userUpdateView(UpdateAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer
    permission_classes = [IsAuthenticated]


class userCreateView(CreateAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer
    permission_classes = [IsAuthenticated]


class userDeleteView(DestroyAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer
    permission_classes = [IsAuthenticated]

class userAllCreateView(ListCreateAPIView):
     queryset = AdvancedModel.objects.all()
     serializer_class = User2Serilizer
     permission_classes = [IsAuthenticated]


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer
    permission_classes = [IsAuthenticated]

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = AdvancedModel.objects.all()
    serializer_class = User2Serilizer
    permission_classes = [IsAuthenticated]


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
      queryset = AdvancedModel.objects.all()
      serializer_class = User2Serilizer
      permission_classes = [IsAuthenticated]
