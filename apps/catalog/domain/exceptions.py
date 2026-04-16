from apps.core.exceptions import AppError


class AIServiceError(AppError):
    code = "AI-SERVICE-ERROR"


class NoProductsFound(AppError):
    code = "PRODUCTS-NOT-FOUND"
