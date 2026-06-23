from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User10Model
from .serializers import User10Serilizer
from rest_framework.permissions import IsAuthenticated

class userAllView(ListAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]

class userDetailView(RetrieveAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]

class userUpdateView(UpdateAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]

class userCreateView(CreateAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]

class userDeleteView(DestroyAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]

class userAllCreateView(ListCreateAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]

class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]

class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
    permission_classes = [IsAuthenticated]