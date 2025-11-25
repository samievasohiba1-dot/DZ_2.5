from django.urls import path
from apps.product.views import SettingsAPIView, SettingsCreateAPIView

urlpatterns = [
    path("list-brand/", SettingsAPIView.as_view(), name='list-name'),
    path("create-brand/", SettingsCreateAPIView.as_view(), name='create-name'),
]