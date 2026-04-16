"""class AppError(Exception):
    code: str = "APP-ERROR"
    status_code: int = 400

    def __init__(self, message: str, code: str | None = None, status_code=400):
        super().__init__(message)
        self.code = code
        self.message = message
        self.status_code = status_code

    def toDict(self):
        return {"code": self.code, "message": self.message}


class TaggingFailed(AppError):
    pass


class IndexingFailed(AppError):
    code = "INDEXING-FAILED"


class ProductsNotFound(AppError):
    code = "PRODUCTS-NOT-FOUND"


class AuthenticationFailed(AppError):
    code = "USER-NOT-FOUND"


class ValueError(AppError):
    code = "VALUE-ERROR"


class UserNotFound(AppError):
    code = "USER-NOT-FOUND"


class InvalidUserIdentification(AppError):
    code = "INVALID-USER-IDENTIFICATION"
"""


class AppError(Exception):
    code: str = "APP_ERROR"
    status_code: int = 400
    retryable: bool = False

    def __init__(
        self, message: str, code: str | None = None, status_code: int | None = None
    ):
        super().__init__(message)
        self.code = code or self.code
        self.message = message
        self.status_code = status_code or self.status_code

    def to_dict(self):
        return {
            "code": self.code,
            "message": self.message,
        }


class AuthenticationFailed(AppError):
    code = "USER-NOT-FOUND"


class TransientError(AppError):
    pass


class InfrastractureError(TransientError):
    code: str = "INFRASTRACTURE-ERROR"


class ApiTimeoutError(InfrastractureError):
    code: str = "API_TIMEOUT_ERROR"
    message: str = "API Timeout Error"


class FetalError(AppError):
    pass


class ValueError(FetalError):
    code: str = "VALUE-ERROR"


class DomainError(AppError):
    code: str = "DOMAIN-ERROR"


class DomainValidationError(DomainError):
    code: str = "DOMAIN-VALIDATION-ERROR"


class NotFoundError(DomainError):
    code: str = "NOT-FOUND-EXCEPTION"


class UserNotFound(NotFoundError):
    code: str = "USER-NOT-FOUND-EXCEPTION"


class UserAlreadyExists(DomainError):
    code: str = "USER-ALREADY-EXISTS"


class UnauthorizedFieldError(DomainValidationError):
    code: str = "UNAUTHORIZED-FIELD-ERROR"


class StorageAccessDenied(AppError):
    code: str = "STORAGE-ACCESS-DENIED"


class StorageSystemError(AppError):
    code: str = "STORAGE-SYSTEM-ERROR"


class InvalidAIResponse(AppError):
    code: str = "INVALID-AI-RESPONSE"
