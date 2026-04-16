from apps.users.domain.ports.user_port import UserPort
from apps.core.domain.ports.email_port import EmailPort
from apps.users.domain.ports.user_port import UserPort
from apps.core.exceptions import DomainValidationError
from django.core import signing
import logging

logger = logging.getLogger(__name__)


class ConfirmResetPasswordUsecase:

    def __init__(self, user_port: UserPort):
        self.user_port = user_port

    def execute(self, token: str, new_password: str):
        try:
            # 1. get user by token
            user = signing.loads(token)

            # 2. update password
            self.user_port.update_password(id=user["id"], password=new_password)
        except (TypeError, ValueError, OverflowError) as e:
            logger.error(str(e))
            raise DomainValidationError(str(e))
