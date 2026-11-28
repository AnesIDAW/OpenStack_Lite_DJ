from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from common.permissions import IsAdminOrReadOnly

from .models import Flavor
from .serializers import FlavorSerializer


class FlavorViewSet(viewsets.ModelViewSet):
    queryset = Flavor.objects.all()
    serializer_class = FlavorSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]