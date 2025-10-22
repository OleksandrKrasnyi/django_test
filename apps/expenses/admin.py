from django.contrib import admin

from apps.expenses.models import Expense


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    """Admin configuration for Expense model."""

    list_display = ["title", "user", "amount", "category", "date", "created_at"]
    list_filter = ["category", "date", "created_at", "user"]
    search_fields = ["title", "user__username", "user__email"]
    date_hierarchy = "date"
    ordering = ["-date", "-created_at"]
    readonly_fields = ["created_at", "updated_at"]

    fieldsets = (
        (
            "Expense Information",
            {
                "fields": ("user", "title", "amount", "category", "date"),
            },
        ),
        (
            "Timestamps",
            {
                "fields": ("created_at", "updated_at"),
                "classes": ("collapse",),
            },
        ),
    )

    list_per_page = 25

    def get_queryset(self, request):
        """Optimize queryset with select_related."""
        qs = super().get_queryset(request)
        return qs.select_related("user")
