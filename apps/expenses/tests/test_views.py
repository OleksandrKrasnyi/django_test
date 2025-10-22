from datetime import date

import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from apps.expenses.tests.factories import ExpenseFactory, UserFactory

User = get_user_model()


@pytest.mark.django_db
class TestExpenseViewSet:
    def test_list_expenses(self):
        client = APIClient()
        ExpenseFactory.create_batch(3)
        response = client.get("/api/expenses/")
        assert response.status_code == 200
        assert len(response.data["results"]) == 3

    def test_create_expense(self):
        client = APIClient()
        user = UserFactory()
        data = {
            "user": user.id,
            "title": "Test Expense",
            "amount": "100.50",
            "date": str(date.today()),
            "category": "Food",
        }
        response = client.post("/api/expenses/", data)
        assert response.status_code == 201

    def test_by_date_range(self):
        client = APIClient()
        user = UserFactory()
        ExpenseFactory.create_batch(3, user=user)
        response = client.get(
            f"/api/expenses/by-date-range/?user_id={user.id}&start_date=2025-01-01&end_date=2025-12-31"
        )
        assert response.status_code == 200

    def test_category_summary(self):
        client = APIClient()
        user = UserFactory()
        ExpenseFactory.create_batch(3, user=user, date=date.today())
        response = client.get(
            f"/api/expenses/category-summary/?user_id={user.id}&month=2025-10"
        )
        assert response.status_code == 200
        assert "summary" in response.data
