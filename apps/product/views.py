from django.shortcuts import render
from rest_framework import generics

# Create your views here.

from apps.product.models import Settings
from apps.product.serializers import SettingsSerializers

class SettingsAPIView(generics.ListAPIView):
    queryset = Settings.objects.all()
    serializer_class = SettingsSerializers

class SettingsCreateAPIView(generics.CreateAPIView):
    queryset = Settings.objects.all()
    serializer_class = SettingsSerializers

class SettingsUpdateAPIView(generics.UpdateAPIView):
    queryset = Settings.objects.all()
    serializer_class = SettingsSerializers

class SettingsDeleteAPIView(generics.DestroyAPIView):
    queryset = Settings.objects.all()
    serializer_class = SettingsSerializers



