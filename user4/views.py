from rest_framework.generics import (ListAPIView,RetrieveAPIView,
UpdateAPIView,CreateAPIView,DestroyAPIView,ListCreateAPIView,
RetrieveUpdateAPIView,RetrieveDestroyAPIView,RetrieveUpdateDestroyAPIView)
from .models import Product
from .serializers import User4Serilizer
from rest_framework.permissions import IsAuthenticated

class userAllView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class =  User4Serilizer
    permission_classes = [IsAuthenticated]

class userDetailView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class =  User4Serilizer
    permission_classes = [IsAuthenticated]

class userUpdateView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer
    permission_classes = [IsAuthenticated]

class userCreateView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer
    permission_classes = [IsAuthenticated]

class userDeleteView(DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer
    permission_classes = [IsAuthenticated]

class userAllCreateView(ListCreateAPIView):
     queryset = Product.objects.all()
     serializer_class = User4Serilizer
     permission_classes = [IsAuthenticated] 


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer
    permission_classes = [IsAuthenticated]
class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = User4Serilizer
    permission_classes = [IsAuthenticated]

class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
      queryset = Product.objects.all()
      serializer_class = User4Serilizer
      permission_classes = [IsAuthenticated]