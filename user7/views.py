from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User7Model
from .serializers import User7Serilizer


class userAllView(ListAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer


class userDetailView(RetrieveAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer


class userUpdateView(UpdateAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer


class userCreateView(CreateAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer


class userDeleteView(DestroyAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer


class userAllCreateView(ListCreateAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer


class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User7Model.objects.all()
    serializer_class = User7Serilizer
