from rest_framework import serializers

from .models import Image


class ImageSerializer(serializers.ModelSerializer):
    owner = serializers.CharField(source="project_id", read_only=True)

    class Meta:
        model = Image
        fields = ["id", "name", "status", "visibility", "disk_format",
                  "container_format", "min_disk", "min_ram", "size",
                  "owner", "created_at", "updated_at"]
        read_only_fields = ["id", "status", "size", "created_at", "updated_at"]