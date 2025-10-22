from django.contrib.auth import get_user_model
from rest_framework import mixins, viewsets

from apps.users.serializers import UserSerializer

User = get_user_model()


class UserViewSet(
    mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet
):
    """ViewSet for User model (read-only: list and retrieve only)."""

    queryset = User.objects.all()
    serializer_class = UserSerializer
