from rest_framework import serializers
from apps.product.models import Settings

class SettingsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Settings
        fields = ['id', 'title']