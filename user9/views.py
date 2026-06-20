from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User9Model
from .serializers import User9Serilizer


class userAllView(ListAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer


class userDetailView(RetrieveAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer


class userUpdateView(UpdateAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer


class userCreateView(CreateAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer


class userDeleteView(DestroyAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer


class userAllCreateView(ListCreateAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer


class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User9Model.objects.all()
    serializer_class = User9Serilizer
