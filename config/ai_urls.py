from django.conf import settings

AI_ENDPOINTS = {
    "sync_products": settings.AI_URL + "/api/v1/sync/products",
    "sync_categories": settings.AI_URL + "/api/v1/sync/categories",
}