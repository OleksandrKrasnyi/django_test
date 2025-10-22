from decimal import Decimal

from django.utils import timezone
from rest_framework import serializers

from apps.expenses.models import Expense


class ExpenseSerializer(serializers.ModelSerializer):
    """Serializer for Expense model with custom validations."""

    user_details = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Expense
        fields = [
            "id",
            "user",
            "user_details",
            "title",
            "amount",
            "date",
            "category",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at", "user_details"]

    def get_user_details(self, obj: Expense) -> dict:
        """Return user details for nested representation."""
        return {
            "id": obj.user.id,
            "username": obj.user.username,
            "email": obj.user.email,
        }

    def validate_amount(self, value: Decimal) -> Decimal:
        """Validate that amount is positive."""
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than 0.")
        return value

    def validate_date(self, value) -> str:
        """Validate that date is not in the future."""
        if value > timezone.now().date():
            raise serializers.ValidationError("Date cannot be in the future.")
        return value

    def validate_category(self, value: str) -> str:
        """Validate that category is one of the allowed choices."""
        valid_categories = [choice[0] for choice in Expense.CategoryChoices.choices]
        if value not in valid_categories:
            raise serializers.ValidationError(
                f"Category must be one of: {', '.join(valid_categories)}"
            )
        return value
