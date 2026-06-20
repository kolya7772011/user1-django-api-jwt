from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User8Model
from .serializers import User8Serilizer


class userAllView(ListAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer


class userDetailView(RetrieveAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer


class userUpdateView(UpdateAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer


class userCreateView(CreateAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer


class userDeleteView(DestroyAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer


class userAllCreateView(ListCreateAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer


class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User8Model.objects.all()
    serializer_class = User8Serilizer
