from django.db import models

from common.mixins import BaseModel


class Flavor(BaseModel):
    name = models.CharField(max_length=64, unique=True)
    vcpus = models.PositiveIntegerField()
    ram = models.PositiveIntegerField()    # MB
    disk = models.PositiveIntegerField()   # GB

    def __str__(self):
        return self.name