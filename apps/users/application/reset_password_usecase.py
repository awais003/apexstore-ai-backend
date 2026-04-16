from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from apps.core.domain.ports.email_port import EmailPort
from apps.users.domain.ports.user_port import UserPort
from django.core import signing


class ResetPasswordUsecase:

    def __init__(self, email_port: EmailPort, user_port: UserPort):
        self.email_port = email_port
        self.user_port = user_port

    def execute(self, email: str, frontend_url: str):
        user = self.user_port.get_user_by_email(email)
        token = signing.dumps(user)

        return self.email_port.send_password_reset_email(
            email=user["email"], token=token, frontend_url=frontend_url
        )
