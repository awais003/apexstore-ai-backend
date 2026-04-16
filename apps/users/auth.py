from ninja.security import HttpBearer
from django.contrib.auth import get_user_model
from ninja_jwt.tokens import AccessToken
import logging

logger = logging.getLogger(__name__)

User = get_user_model()


class AdminAuth(HttpBearer):
    def authenticate(self, request, token):
        try:
            # 1. Manually decode and validate the token
            validated_token = AccessToken(token)
            user_id = validated_token["user_id"]

            # 2. Fetch the user from the database
            user = User.objects.get(id=user_id)

            # 3. Check for Admin/Staff status
            if user.is_active and user.is_staff:
                return user

            raise None  # type: ignore

        except Exception:
            # If token is expired, malformed, or user doesn't exist
            return None
