from django.core.management.base import BaseCommand

from glance.models import Image
from keystone.models import Project, Role, RoleAssignment, User
from nova.models import Flavor


class Command(BaseCommand):
    help = "Create default users, project, roles, flavors and a base image"

    def handle(self, *args, **options):
        project, _ = Project.objects.get_or_create(name="demo")
        admin_role, _ = Role.objects.get_or_create(name="admin")
        member_role, _ = Role.objects.get_or_create(name="member")

        for name, password, role in [("admin", "admin123", admin_role),
                                     ("demo", "demo123", member_role)]:
            user, created = User.objects.get_or_create(name=name)
            if created:
                user.set_password(password)
                user.save()
            RoleAssignment.objects.get_or_create(user=user, project=project, role=role)

        for name, vcpus, ram, disk in [("m1.tiny", 1, 512, 1), ("m1.small", 1, 2048, 20),
                                       ("m1.medium", 2, 4096, 40), ("m1.large", 4, 8192, 80)]:
            Flavor.objects.get_or_create(name=name, defaults={"vcpus": vcpus, "ram": ram, "disk": disk})

        if not Image.objects.filter(name="cirros").exists():
            Image.objects.create(name="cirros", visibility="public", size=13287936, project=project)

        self.stdout.write(self.style.SUCCESS(
            "Seeded: admin/admin123 (admin) and demo/demo123 (member) on project demo"))