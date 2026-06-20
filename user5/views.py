from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User5Model
from .serializers import User5Serilizer


class userAllView(ListAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer


class userDetailView(RetrieveAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer


class userUpdateView(UpdateAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer


class userCreateView(CreateAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer


class userDeleteView(DestroyAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer


class userAllCreateView(ListCreateAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer


class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User5Model.objects.all()
    serializer_class = User5Serilizer
