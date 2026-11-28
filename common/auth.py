from django.utils import timezone
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from keystone.models import Token


class TokenAuthentication(BaseAuthentication):
    def authenticate(self, request):
        token_id = request.headers.get("X-Auth-Token")
        if not token_id:
            return None  # no credentials; IsAuthenticated will reject

        try:
            token = Token.objects.select_related("user", "project").get(pk=token_id)
        except Token.DoesNotExist:
            raise AuthenticationFailed("Invalid token")

        if token.expires_at <= timezone.now():
            raise AuthenticationFailed("Token expired")
        if not token.user.enabled or not token.project.enabled:
            raise AuthenticationFailed("User or project disabled")

        # request.user -> Keystone user, request.auth -> Token (token.project is the scope)
        return (token.user, token)

    def authenticate_header(self, request):
        return "Keystone"  # makes DRF return 401 instead of 403