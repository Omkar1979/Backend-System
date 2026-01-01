"""
Views for tasks app
"""
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from drf_yasg.utils import swagger_auto_schema
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsOwnerOrAdmin, IsAdminOnly


class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Task CRUD operations
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin, IsAdminOnly]
    
    def get_queryset(self):
        """
        Filter tasks based on user role
        - Admin users see all tasks
        - Regular users see only their own tasks
        """
        user = self.request.user
        if user.is_admin:
            return Task.objects.all()
        return Task.objects.filter(created_by=user)
    
    @swagger_auto_schema(
        operation_description="Create a new task",
        responses={201: TaskSerializer, 400: 'Bad Request'}
    )
    def create(self, request, *args, **kwargs):
        """Create a new task"""
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="List all tasks (filtered by user role)",
        responses={200: TaskSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        """List tasks"""
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retrieve a specific task",
        responses={200: TaskSerializer, 404: 'Not Found'}
    )
    def retrieve(self, request, *args, **kwargs):
        """Retrieve a task"""
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Update a task (full update)",
        responses={200: TaskSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def update(self, request, *args, **kwargs):
        """Update a task"""
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Partially update a task",
        responses={200: TaskSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def partial_update(self, request, *args, **kwargs):
        """Partially update a task"""
        return super().partial_update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Delete a task (admin only)",
        responses={204: 'No Content', 403: 'Forbidden', 404: 'Not Found'}
    )
    def destroy(self, request, *args, **kwargs):
        """Delete a task (admin only)"""
        return super().destroy(request, *args, **kwargs)

