from abc import ABC, abstractmethod


class EmailPort(ABC):

    def send_password_reset_email(self, email, token, frontend_url):
        pass
