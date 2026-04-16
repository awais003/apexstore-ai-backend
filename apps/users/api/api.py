from apps.users.api.schema.user_schema import (
    LoginRequestSchema,
    RegisterUserRequestSchema,
    ResetPasswordSchema,
    ConfirmResetPasswordSchema,
)
from apps.users.application.login_usecase import LoginUsecase
from apps.users.application.register_user_usecase import RegisterUserUsecase
from apps.core.exceptions import AuthenticationFailed, AppError
from apps.users.infrastracture.adapters.auth_adapter import AuthAdapter
from apps.users.infrastracture.adapters.user_adapter import UserAdapter
from apps.core.utils.app_utils import success_response, error_response
from rest_framework import status
from ninja_extra import ControllerBase, api_controller, http_post, http_get
from ninja_jwt.authentication import JWTAuth
from apps.users.application.reset_password_usecase import ResetPasswordUsecase
from apps.users.infrastracture.adapters.user_adapter import UserAdapter
from apps.core.infrastracture.adapters.email_adapter import EmailAdapter
from django.conf import settings
from apps.users.infrastracture.adapters.user_adapter import UserAdapter
from apps.users.application.confirm_reset_password_usecase import (
    ConfirmResetPasswordUsecase,
)


@api_controller("/auth", tags=["Authentication"])
class AuthController(ControllerBase):

    @http_post("/login")
    def login(self, data: LoginRequestSchema):
        try:
            usecase = LoginUsecase(auth_port=AuthAdapter())
            result = usecase.execute(username=data.email, password=data.password)
            return success_response(data=result)
        except AuthenticationFailed as e:
            return error_response(
                error=e.to_dict(), status_code=status.HTTP_401_UNAUTHORIZED
            )
        except Exception as e:
            return error_response(error={"code": "UNEXPECTED-ERROR", "message": str(e)})

    @http_post("/register")
    def register(self, data: RegisterUserRequestSchema):
        try:
            usecase = RegisterUserUsecase(user_port=UserAdapter())
            result = usecase.execute(user_data=data.dict())
            return success_response(data=result)
        except AppError as e:
            return error_response(
                error=e.to_dict(), status_code=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return error_response(
                error={"code": "UNEXPECTED-ERROR", "message": str(e)},
                status_code=status.HTTP_400_BAD_REQUEST,
            )

    @http_get("/user", auth=JWTAuth())
    def get_auth_user(self, request):
        user = request.auth
        return success_response(
            {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "role": user.role,
            },
        )

    @http_post("password/reset")
    def reset_password(self, data: ResetPasswordSchema):
        frontend_url = settings.FRONTEND_URL
        email = data.email

        usecase = ResetPasswordUsecase(
            email_port=EmailAdapter(), user_port=UserAdapter()
        )

        try:
            usecase.execute(email=email, frontend_url=frontend_url)
            data = {  # type: ignore
                "message": "Password reset email is sent to your registered email address"
            }
            return success_response(data=data)
        except AppError as e:
            return error_response(
                error=e.to_dict(), status_code=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return error_response(
                error={"code": "UNEXPECTED-ERROR", "message": str(e)},
                status_code=status.HTTP_400_BAD_REQUEST,
            )

    @http_post("password/reset/confirm")
    def confirm_reset_password(self, data: ConfirmResetPasswordSchema):
        token = data.token
        new_password = data.new_password

        usecase = ConfirmResetPasswordUsecase(user_port=UserAdapter())
        try:
            usecase.execute(token=token, new_password=new_password)
            response_data = {"message": "Password reset successfully"}
            return success_response(data=response_data)
        except AppError as e:
            return error_response(
                error=e.to_dict(), status_code=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return error_response(
                error={"code": "UNEXPECTED-ERROR", "message": str(e)},
                status_code=status.HTTP_400_BAD_REQUEST,
            )
