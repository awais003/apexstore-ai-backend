from ninja import Schema
from pydantic import Field


class LoginRequestSchema(Schema):
    email: str = Field(..., min_length=1, examples="admin@apexstore.ai")  # type: ignore
    password: str = Field(..., min_length=6)


class RegisterUserRequestSchema(Schema):
    name: str = Field(..., min_length=1)
    password: str = Field(..., min_length=6)
    email: str = Field(..., min_length=1)


class ResetPasswordSchema(Schema):
    email: str = Field(..., min_length=1)


class ConfirmResetPasswordSchema(Schema):
    token: str = Field(..., min_length=1)
    new_password: str = Field(..., min_length=6)
