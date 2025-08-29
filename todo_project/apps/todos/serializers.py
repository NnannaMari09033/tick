from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Todo, Category
from django.utils import timezone

class CategorySerializer(serializers.ModelSerializer):
    todos_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'color', 'todos_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_todos_count(self, obj):
        return obj.todos.count()

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class TodoSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    is_overdue = serializers.SerializerMethodField()

    class Meta:
        model = Todo
        fields = [
            'id', 'title', 'description', 'completed', 'priority',
            'due_date', 'category', 'category_name', 'is_overdue',
            'created_at', 'updated_at', 'completed_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'completed_at']

    def get_is_overdue(self, obj):
        if obj.due_date and not obj.completed:
            return obj.due_date < timezone.now()
        return False

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class UserSerializer(serializers.ModelSerializer):
    todos_count = serializers.SerializerMethodField()
    completed_todos_count = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name',
                 'todos_count', 'completed_todos_count', 'date_joined']
        read_only_fields = ['id', 'date_joined']

    def get_todos_count(self, obj):
        return obj.todos.count()

    def get_completed_todos_count(self, obj):
        return obj.todos.filter(completed=True).count()
