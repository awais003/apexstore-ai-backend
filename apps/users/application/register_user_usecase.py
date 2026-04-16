from apps.users.domain.ports.user_port import UserPort
from typing import Dict, Any
from apps.core.exceptions import UserAlreadyExists


class RegisterUserUsecase:

    def __init__(self, user_port: UserPort):
        self.user_port = user_port

    def execute(self, user_data: Dict[str, Any]):
        if self.user_port.exists_by_email(email=user_data["email"]):
            raise UserAlreadyExists("User already exists with this email")

        return self.user_port.create_user(user_data=user_data)
