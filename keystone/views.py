from django.utils import timezone
from rest_framework import serializers
from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Project, RoleAssignment, Token, User


class TokenView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        try:
            creds = request.data["auth"]["identity"]["password"]["user"]
            project_name = request.data["auth"]["scope"]["project"]["name"]
            username, password = creds["name"], creds["password"]
        except (KeyError, TypeError):
            return Response({"error": {"code": 400, "message": "Malformed auth request"}}, status=400)

        user = User.objects.filter(name=username, enabled=True).first()
        if not user or not user.check_password(password):
            return Response({"error": {"code": 401, "message": "Invalid credentials"}}, status=401)

        project = Project.objects.filter(name=project_name, enabled=True).first()
        assignments = RoleAssignment.objects.filter(user=user, project=project).select_related("role")
        if not project or not assignments.exists():
            return Response({"error": {"code": 401, "message": "No access to project"}}, status=401)

        token = Token.objects.create(user=user, project=project)
        body = {
            "token": {
                "user": {"id": str(user.id), "name": user.name},
                "project": {"id": str(project.id), "name": project.name},
                "roles": [{"id": str(a.role.id), "name": a.role.name} for a in assignments],
                "issued_at": token.issued_at.isoformat(),
                "expires_at": token.expires_at.isoformat(),
            }
        }
        response = Response(body, status=201)
        response["X-Subject-Token"] = token.id  # real Keystone returns the token here
        return response


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "name", "description", "enabled"]


class ProjectListView(ListAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer