from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User10Model
from .serializers import User10Serilizer


class userAllView(ListAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer


class userDetailView(RetrieveAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer


class userUpdateView(UpdateAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer


class userCreateView(CreateAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer


class userDeleteView(DestroyAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer


class userAllCreateView(ListCreateAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer


class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User10Model.objects.all()
    serializer_class = User10Serilizer
