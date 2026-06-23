from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User6Model
from .serializers import User6Serilizer
from rest_framework.permissions import IsAuthenticated

class userAllView(ListAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]

class userDetailView(RetrieveAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]

class userUpdateView(UpdateAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]

class userCreateView(CreateAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]

class userDeleteView(DestroyAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]

class userAllCreateView(ListCreateAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]

class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]

class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]

class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
    permission_classes = [IsAuthenticated]