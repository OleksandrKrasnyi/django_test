"""
URL configuration for expense_tracker project.
"""

from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from rest_framework.routers import DefaultRouter

from apps.expenses.views import ExpenseViewSet
from apps.users.views import UserViewSet

# Create a single router for all API endpoints
router = DefaultRouter()
router.register(r"expenses", ExpenseViewSet, basename="expense")
router.register(r"users", UserViewSet, basename="user")

urlpatterns = [
    # Admin
    path("admin/", admin.site.urls),
    # API endpoints
    path("api/", include(router.urls)),
    # API Documentation (Swagger/OpenAPI)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]
