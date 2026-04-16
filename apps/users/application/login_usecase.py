from apps.users.domain.ports.auth_port import AuthPort
from typing import Dict


class LoginUsecase:

    def __init__(self, auth_port: AuthPort):
        self.auth_port = auth_port

    def execute(self, username: str, password: str) -> Dict:
        result = self.auth_port.authenticate(username=username, password=password)
        return result
