"""
Serializers for tasks app
"""
from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """
    Serializer for Task model
    """
    created_by_email = serializers.EmailField(source='created_by.email', read_only=True)
    
    class Meta:
        model = Task
        fields = ('id', 'title', 'description', 'status', 'created_by', 'created_by_email', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_by', 'created_at', 'updated_at')
    
    def create(self, validated_data):
        """Create a new task and assign it to the current user"""
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)

