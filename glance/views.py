from django.db.models import Q

from common.views import ProjectScopedViewSet

from .models import Image
from .serializers import ImageSerializer


class ImageViewSet(ProjectScopedViewSet):
    queryset = Image.objects.all()
    serializer_class = ImageSerializer

    def get_queryset(self):
        project = self.request.auth.project
        if self.action in ("list", "retrieve"):
            # you can see your own images plus anyone's public images
            return Image.objects.filter(Q(project=project) | Q(visibility="public"))
        # but you can only modify or delete your own
        return Image.objects.filter(project=project)