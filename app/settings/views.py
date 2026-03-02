from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.settings.models import Settings
from .serializers import SettingsSerializer
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

class PublicSettingsListAPIView(APIView):
    def get(self, request):
        queryset = Settings.objects.filter(is_public=True).order_by('key')
        serializer = SettingsSerializer(queryset, many=True)
        return Response(serializer.data)

class PublicSettingsDetailAPIView(APIView):
    def get(self, request, key):
        setting = get_object_or_404(Settings, key=key, is_public=True)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data)

class AdminSettingsListCreateAPIView(ListCreateAPIView):
    queryset = Settings.objects.all().order_by('key')
    serializer_class = SettingsSerializer
    permission_classes = [IsAuthenticated]
    
class AdminSettingsRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Settings.objects.all()
    serializer_class = SettingsSerializer
    permission_classes = [IsAuthenticated]