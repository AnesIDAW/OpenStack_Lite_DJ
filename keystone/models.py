import secrets
from datetime import timedelta

from django.contrib.auth.hashers import check_password, make_password
from django.db import models
from django.utils import timezone

from common.mixins import BaseModel


class Project(BaseModel):
    name = models.CharField(max_length=64, unique=True)
    description = models.TextField(blank=True)
    enabled = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Role(BaseModel):
    name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.name


class User(BaseModel):
    name = models.CharField(max_length=64, unique=True)
    password = models.CharField(max_length=128)
    enabled = models.BooleanField(default=True)

    # DRF's IsAuthenticated looks for this attribute on request.user
    is_authenticated = True

    def set_password(self, raw):
        self.password = make_password(raw)

    def check_password(self, raw):
        return check_password(raw, self.password)

    def __str__(self):
        return self.name


class RoleAssignment(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("user", "project", "role")


def default_expiry():
    return timezone.now() + timedelta(hours=1)

def generate_token_id():
    return secrets.token_urlsafe(32)

class Token(models.Model):
    id = models.CharField(primary_key=True, max_length=64,
                          default=generate_token_id)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    issued_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(default=default_expiry)