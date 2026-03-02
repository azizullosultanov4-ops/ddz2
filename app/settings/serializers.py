from rest_framework import serializers
from .models import Settings
import re

class SettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Settings
        fields = ['id', 'key', 'title', 'description', 'is_public', 'updated_at']

    def validate_key(self, value):
        
        if not re.match(r'^[a-z_]+$', value):
            raise serializers.ValidationError("Ключ может содержать только латинские буквы и нижнее подчёркивание.")
        return value

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Заголовок должен быть минимум 3 символа.")
        return value

    def validate_description(self, value):
        if len(value) < 10:
            raise serializers.ValidationError("Описание должен быть минимум 10 символов.")
        return value