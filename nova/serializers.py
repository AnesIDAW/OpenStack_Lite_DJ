from rest_framework import serializers

from .models import Flavor


class FlavorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Flavor
        fields = ["id", "name", "vcpus", "ram", "disk"]
        read_only_fields = ["id"]