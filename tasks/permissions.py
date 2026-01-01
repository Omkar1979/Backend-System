"""
Custom permissions for tasks app
"""
from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object or admins to edit it.
    Delete is handled separately - only admins can delete.
    """
    
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any authenticated user
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Delete is handled by IsAdminOnly permission
        if request.method == 'DELETE':
            return False
        
        # Update permissions are only allowed to the owner of the task or admin
        return obj.created_by == request.user or request.user.is_admin


class IsAdminOnly(permissions.BasePermission):
    """
    Custom permission to only allow admins to delete objects.
    """
    
    def has_permission(self, request, view):
        # Delete permissions are only allowed to admins
        if request.method == 'DELETE':
            return request.user.is_authenticated and request.user.is_admin
        return True
    
    def has_object_permission(self, request, view, obj):
        # Delete permissions are only allowed to admins
        if request.method == 'DELETE':
            return request.user.is_authenticated and request.user.is_admin
        return True

