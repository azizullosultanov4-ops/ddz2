from django.urls import path
from app.settings.views import (
    PublicSettingsListAPIView, 
    PublicSettingsDetailAPIView,
    AdminSettingsListCreateAPIView,
    AdminSettingsRetrieveUpdateDestroyAPIView
)

urlpatterns = [
    path('public/settings/', PublicSettingsListAPIView.as_view(), name='public-settings-list'),
    path('public/settings/', PublicSettingsDetailAPIView.as_view(), name='public-settings-detail'),
    path('admin/settings/', AdminSettingsListCreateAPIView.as_view(), name='admin-settings-list-create'),
    path('admin/settings/<int:pk>/', AdminSettingsRetrieveUpdateDestroyAPIView.as_view(), name='admin-settings-detail'),
]