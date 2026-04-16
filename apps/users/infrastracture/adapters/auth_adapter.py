from apps.users.domain.ports.auth_port import AuthPort
from django.contrib.auth import authenticate
from apps.core.exceptions import AuthenticationFailed
from ninja_jwt.tokens import RefreshToken


class AuthAdapter(AuthPort):

    def authenticate(self, username, password):
        user = authenticate(username=username, password=password)

        if not user:
            raise AuthenticationFailed("Invalid credentials or user may not found!")

        token = RefreshToken.for_user(user=user)

        return {
            "access_token": str(token.access_token),  # type: ignore
            "refresh": str(token),
            "user": {"id": user.id, "email": user.email, "role": user.role},  # type: ignore
        }
