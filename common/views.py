from rest_framework import viewsets


class ProjectScopedViewSet(viewsets.ModelViewSet):
    """Only shows objects of the token's project, and stamps new ones with it."""

    def get_queryset(self):
        return super().get_queryset().filter(project=self.request.auth.project)

    def perform_create(self, serializer):
        serializer.save(project=self.request.auth.project)