from rest_framework import serializers
from .models import Application, STATUS_CHOICES

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = (
            'id', 'company_name', 'role', 'status', 'applied_date', 
            'notes', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def validate_applied_date(self, value):
        from datetime import date
        if value > date.today():
            raise serializers.ValidationError("Applied date cannot be in the future")
        return value

class ApplicationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ('company_name', 'role', 'status', 'applied_date', 'notes')
    
    def validate_applied_date(self, value):
        from datetime import date
        if value > date.today():
            raise serializers.ValidationError("Applied date cannot be in the future")
        return value
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
