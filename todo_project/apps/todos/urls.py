from django.urls import path
from . import views

urlpatterns = [
    path('', views.TodoListCreateView.as_view(), name='todo-list-create'),
    path('<int:pk>/', views.TodoDetailView.as_view(), name='todo-detail'),
    path('categories/', views.CategoryListCreateView.as_view(), name='category-list-create'),
    path('categories/<int:pk>/', views.CategoryDetailView.as_view(), name='category-detail'),
    path('stats/', views.user_stats, name='user-stats'),
    path('bulk-complete/', views.bulk_complete_todos, name='bulk-complete'),
]
