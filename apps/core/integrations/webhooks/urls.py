from django.urls import path
from .api import ai_webhook

urlpatterns = [path("ai", ai_webhook)]
