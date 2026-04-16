from apps.core.domain.ports.email_port import EmailPort
from django.template.loader import render_to_string
from django.core.mail import send_mail
from urllib.parse import urlencode


class EmailAdapter(EmailPort):

    def send_password_reset_email(self, email, token, frontend_url):
        params = urlencode(
            {
                "email": email,
            }
        )
        context = {
            "reset_url": f"{frontend_url}/password-reset/{token}?{params}",
            "email": email,
        }

        message = render_to_string("emails/password_reset.html", context)

        return send_mail(
            subject="Reset your Apexstore password",
            message=message,
            from_email=None,
            recipient_list=[email],
            html_message=message,
        )
