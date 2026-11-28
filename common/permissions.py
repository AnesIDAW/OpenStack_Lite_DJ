from rest_framework.permissions import SAFE_METHODS, BasePermission

from keystone.models import RoleAssignment


class IsAdminOrReadOnly(BasePermission):
    """Anyone authenticated can read; only the 'admin' role can write."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return RoleAssignment.objects.filter(
            user=request.user,
            project=request.auth.project,  # request.auth is the Token
            role__name="admin",
        ).exists()