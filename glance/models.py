from django.db import models

from common.mixins import BaseModel
from keystone.models import Project


class Image(BaseModel):
    VISIBILITY = [("private", "private"), ("public", "public")]

    name = models.CharField(max_length=255)
    status = models.CharField(max_length=20, default="active")
    visibility = models.CharField(max_length=10, choices=VISIBILITY, default="private")
    disk_format = models.CharField(max_length=20, default="qcow2")
    container_format = models.CharField(max_length=20, default="bare")
    min_disk = models.PositiveIntegerField(default=0)   # GB
    min_ram = models.PositiveIntegerField(default=0)    # MB
    size = models.BigIntegerField(default=0)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)

    def __str__(self):
        return self.name