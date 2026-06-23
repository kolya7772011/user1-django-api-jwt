from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User8Model
from .serializers import User8Serilizer
from rest_framework.permissions import IsAuthenticated

class userAllView(ListAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]

class userDetailView(RetrieveAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]

class userUpdateView(UpdateAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]

class userCreateView(CreateAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]

class userDeleteView(DestroyAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]

class userAllCreateView(ListCreateAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]

class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]

class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
    permission_classes = [IsAuthenticated]