from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.contrib.auth.models import User
from .models import Todo, Category
from .serializers import TodoSerializer, CategorySerializer, UserSerializer
from .filters import TodoFilter
from django.utils import timezone

class TodoListCreateView(generics.ListCreateAPIView):
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_class = TodoFilter

    def get_queryset(self):
        return Todo.objects.filter(user=self.request.user)

class TodoDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Todo.objects.filter(user=self.request.user)

class CategoryListCreateView(generics.ListCreateAPIView):
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)

class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def user_stats(request):
    user = request.user
    todos = Todo.objects.filter(user=user)

    stats = {
        'total_todos': todos.count(),
        'completed_todos': todos.filter(completed=True).count(),
        'pending_todos': todos.filter(completed=False).count(),
        'overdue_todos': todos.filter(
            completed=False,
            due_date__lt=timezone.now()
        ).count(),
        'high_priority_todos': todos.filter(
            completed=False,
            priority='high'
        ).count(),
    }

    return Response(stats)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def bulk_complete_todos(request):
    todo_ids = request.data.get('todo_ids', [])
    updated = Todo.objects.filter(
        id__in=todo_ids,
        user=request.user
    ).update(completed=True, completed_at=timezone.now())

    return Response({'updated_count': updated})
