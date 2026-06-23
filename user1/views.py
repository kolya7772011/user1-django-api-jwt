from rest_framework.generics import (ListAPIView,RetrieveAPIView,
UpdateAPIView,CreateAPIView,DestroyAPIView,ListCreateAPIView,
RetrieveUpdateAPIView,RetrieveDestroyAPIView,RetrieveUpdateDestroyAPIView)
from .models import User1Model
from .serializers import User1Serilizer
from rest_framework.permissions import IsAuthenticated





class userAllView(ListAPIView):
    queryset = User1Model.objects.all()
    serializer_class =  User1Serilizer
    permission_classes = [IsAuthenticated]

class userDetailView(RetrieveAPIView):
    queryset = User1Model.objects.all()
    serializer_class =  User1Serilizer
    serializer_class =  User1Serilizer
    permission_classes = [IsAuthenticated]

class userUpdateView(UpdateAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer
    serializer_class =  User1Serilizer
    permission_classes = [IsAuthenticated]

class userCreateView(CreateAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer
    permission_classes = [IsAuthenticated]

class userDeleteView(DestroyAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer
    permission_classes = [IsAuthenticated]

class userAllCreateView(ListCreateAPIView):
     queryset = User1Model.objects.all()
     serializer_class = User1Serilizer
     permission_classes = [IsAuthenticated]

class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer
    permission_classes = [IsAuthenticated]

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer
    permission_classes = [IsAuthenticated]

class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):     
    queryset = User1Model.objects.all()
    serializer_class = User1Serilizer
    permission_classes = [IsAuthenticated]