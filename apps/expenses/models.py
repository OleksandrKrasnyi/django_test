from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

User = get_user_model()


def validate_positive_amount(value: Decimal) -> None:
    """Validate that amount is positive (> 0)."""
    if value <= 0:
        raise ValidationError("Amount must be greater than 0.")


def validate_date_not_future(value) -> None:
    """Validate that date is not in the future."""
    if value > timezone.now().date():
        raise ValidationError("Date cannot be in the future.")


class Expense(models.Model):
    """Model representing a user expense."""

    class CategoryChoices(models.TextChoices):
        FOOD = "Food", "Food"
        TRAVEL = "Travel", "Travel"
        UTILITIES = "Utilities", "Utilities"

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="expenses",
        help_text="The user who created this expense",
    )
    title = models.CharField(
        max_length=255,
        help_text="Brief description of the expense",
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[validate_positive_amount],
        help_text="Expense amount (must be positive)",
    )
    date = models.DateField(
        validators=[validate_date_not_future],
        help_text="Date of the expense (cannot be in future)",
    )
    category = models.CharField(
        max_length=20,
        choices=CategoryChoices.choices,
        help_text="Expense category",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date", "-created_at"]
        indexes = [
            models.Index(fields=["user", "date"]),
            models.Index(fields=["user", "category"]),
        ]
        verbose_name = "Expense"
        verbose_name_plural = "Expenses"

    def __str__(self) -> str:
        return f"{self.title} - ${self.amount} ({self.category})"

    def clean(self) -> None:
        """Additional model-level validation."""
        super().clean()
        # Validators are already called, but we can add extra logic here if needed
