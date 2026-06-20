from rest_framework.generics import (ListAPIView,RetrieveAPIView,
UpdateAPIView,CreateAPIView,DestroyAPIView,ListCreateAPIView,
RetrieveUpdateAPIView,RetrieveDestroyAPIView,RetrieveUpdateDestroyAPIView)
from .models import User1Model
from .serializers import User1Serilizer


class userAllView(ListAPIView):
    queryset = User1Model.objects.all()
    serializer_class =  User1Serilizer


class userDetailView(RetrieveAPIView):
    queryset = User1Model.objects.all()
    serializer_class =  User1Serilizer


class userUpdateView(UpdateAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer


class userCreateView(CreateAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer


class userDeleteView(DestroyAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer

class userAllCreateView(ListCreateAPIView):
     queryset = User1Model.objects.all()
     serializer_class = User1Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
      queryset = User1Model.objects.all()
      serializer_class = User1Serilizer
