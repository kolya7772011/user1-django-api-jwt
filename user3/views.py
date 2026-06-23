from rest_framework.generics import (ListAPIView,RetrieveAPIView,
UpdateAPIView,CreateAPIView,DestroyAPIView,ListCreateAPIView,
RetrieveUpdateAPIView,RetrieveDestroyAPIView,RetrieveUpdateDestroyAPIView)
from .models import Order
from .serializers import User3Serilizer
from rest_framework.permissions import IsAuthenticated

class userAllView(ListAPIView):
    queryset = Order.objects.all()
    serializer_class =  User3Serilizer
    permission_classes = [IsAuthenticated]


class userDetailView(RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class =  User3Serilizer
    permission_classes = [IsAuthenticated]


class userUpdateView(UpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer
    permission_classes = [IsAuthenticated]


class userCreateView(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer
    permission_classes = [IsAuthenticated]


class userDeleteView(DestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer
    permission_classes = [IsAuthenticated]

class userAllCreateView(ListCreateAPIView):
     queryset = Order.objects.all()
     serializer_class = User3Serilizer
     permission_classes = [IsAuthenticated]


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer
    permission_classes = [IsAuthenticated]

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = User3Serilizer
    permission_classes = [IsAuthenticated]


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
      queryset = Order.objects.all()
      serializer_class = User3Serilizer
      permission_classes = [IsAuthenticated]
