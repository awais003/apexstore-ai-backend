from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse


def success_response(data=None, status_code=status.HTTP_200_OK):
    return JsonResponse(
        {
            "success": True,
            "data": data,
        },
        status=status_code,
    )


def error_response(error=None, status_code=status.HTTP_400_BAD_REQUEST):
    return JsonResponse(
        {
            "success": False,
            "error": error,
        },
        status=status_code,
    )
