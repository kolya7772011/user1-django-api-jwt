from rest_framework.generics import (ListAPIView, RetrieveAPIView,
                                     UpdateAPIView, CreateAPIView, DestroyAPIView,
                                     ListCreateAPIView, RetrieveUpdateAPIView,
                                     RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView)
from .models import User6Model
from .serializers import User6Serilizer


class userAllView(ListAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer


class userDetailView(RetrieveAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer


class userUpdateView(UpdateAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer


class userCreateView(CreateAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer


class userDeleteView(DestroyAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer


class userAllCreateView(ListCreateAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer


class userDetailUpdateView(RetrieveUpdateAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer


class userDetailDeleteView(RetrieveDestroyAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer


class userRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = User6Model.objects.all()
    serializer_class = User6Serilizer
