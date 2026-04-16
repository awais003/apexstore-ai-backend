from apps.users.domain.ports.user_port import UserPort
from apps.users.models import User
from apps.core.exceptions import UserNotFound


class UserAdapter(UserPort):

    def create_user(self, user_data):
        user = User.objects.create_user(  # type: ignore
            name=user_data["name"],
            email=user_data["email"],
            password=user_data["password"],
            role="customer",
            is_active=True,
        )

        return {"id": user.id, "name": user.name, "email": user.email}

    def exists_by_email(self, email):
        return User.objects.filter(email=email).exists()

    def get_user_by_email(self, email):
        try:
            user = User.objects.get(email=email)

            return {
                "id": user.id,  # type: ignore
                "pk": user.pk,
                "email": user.email,
                "name": user.email,
                "role": user.role,
                "last_login": user.last_login,
            }
        except User.DoesNotExist:
            raise UserNotFound("User does not found with given email")

    def get_user_by_uid(self, uid):
        try:
            user = User.objects.get(pk=uid)
            return {
                "id": user.id,  # type: ignore
                "pk": user.pk,
                "email": user.email,
                "name": user.email,
                "role": user.role,
                "last_login": user.last_login,
            }
        except User.DoesNotExist:
            raise UserNotFound("User does not found with given email")

    def update_password(self, id, password):
        try:
            user = User.objects.get(id=id)
            user.set_password(password)
            user.save()
        except User.DoesNotExist:
            raise UserNotFound("User does not found with given email")
