from datetime import datetime
from decimal import Decimal

from django.db.models import QuerySet, Sum
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.expenses.models import Expense
from apps.expenses.serializers import ExpenseSerializer


class ExpenseViewSet(viewsets.ModelViewSet):
    """ViewSet for Expense model with CRUD and custom actions."""

    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer

    def get_queryset(self) -> QuerySet[Expense]:
        """Optimize queryset with select_related."""
        return Expense.objects.select_related("user")

    @extend_schema(
        parameters=[
            OpenApiParameter(
                name="user_id",
                description="User ID",
                required=True,
                type=int,
            ),
            OpenApiParameter(
                name="start_date",
                description="Start date (YYYY-MM-DD)",
                required=True,
                type=str,
            ),
            OpenApiParameter(
                name="end_date",
                description="End date (YYYY-MM-DD)",
                required=True,
                type=str,
            ),
        ],
        responses={200: ExpenseSerializer(many=True)},
    )
    @action(detail=False, methods=["get"], url_path="by-date-range")
    def by_date_range(self, request):
        """List all expenses for a user within a date range.

        Required query params: user_id, start_date, end_date
        Example: /api/expenses/by-date-range/?user_id=1&start_date=2025-01-01&end_date=2025-01-31
        """
        user_id = request.query_params.get("user_id")
        start_date = request.query_params.get("start_date")
        end_date = request.query_params.get("end_date")

        # Validate query parameters
        if not all([user_id, start_date, end_date]):
            return Response(
                {
                    "error": "Missing required parameters. Provide user_id, start_date, and end_date."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Parse dates
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
        except ValueError:
            return Response(
                {"error": "Invalid date format. Use YYYY-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Filter expenses
        expenses = (
            Expense.objects.filter(user_id=user_id, date__gte=start, date__lte=end)
            .select_related("user")
            .order_by("-date")
        )

        serializer = self.get_serializer(expenses, many=True)
        return Response(serializer.data)

    @extend_schema(
        parameters=[
            OpenApiParameter(
                name="user_id",
                description="User ID",
                required=True,
                type=int,
            ),
            OpenApiParameter(
                name="month",
                description="Month (YYYY-MM)",
                required=True,
                type=str,
            ),
        ],
        responses={
            200: {
                "type": "object",
                "properties": {
                    "user_id": {"type": "integer"},
                    "month": {"type": "string"},
                    "summary": {
                        "type": "object",
                        "additionalProperties": {"type": "string"},
                    },
                    "total": {"type": "string"},
                },
            }
        },
    )
    @action(detail=False, methods=["get"], url_path="category-summary")
    def category_summary(self, request):
        """Calculate total expenses per category for a given month.

        Required query params: user_id, month
        Example: /api/expenses/category-summary/?user_id=1&month=2025-01
        """
        user_id = request.query_params.get("user_id")
        month_str = request.query_params.get("month")

        # Validate query parameters
        if not all([user_id, month_str]):
            return Response(
                {"error": "Missing required parameters. Provide user_id and month."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Parse month
        try:
            month_date = datetime.strptime(month_str, "%Y-%m")
        except ValueError:
            return Response(
                {"error": "Invalid month format. Use YYYY-MM."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Get expenses for the month
        expenses = Expense.objects.filter(
            user_id=user_id,
            date__year=month_date.year,
            date__month=month_date.month,
        ).select_related("user")

        # Calculate summary per category
        summary = {}
        total = Decimal("0.00")

        for category_choice in Expense.CategoryChoices.choices:
            category = category_choice[0]
            category_expenses = expenses.filter(category=category)
            category_total = category_expenses.aggregate(total=Sum("amount"))[
                "total"
            ] or Decimal("0.00")

            if category_total > 0:
                summary[category] = str(category_total)
                total += category_total

        return Response(
            {
                "user_id": int(user_id),
                "month": month_str,
                "summary": summary,
                "total": str(total),
            }
        )
