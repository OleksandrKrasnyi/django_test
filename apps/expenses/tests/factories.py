from datetime import date, timedelta
from decimal import Decimal

import factory
from django.contrib.auth import get_user_model

from apps.expenses.models import Expense

User = get_user_model()


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")


class ExpenseFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Expense

    user = factory.SubFactory(UserFactory)
    title = factory.Faker("sentence", nb_words=3)
    amount = Decimal("100.50")
    date = factory.LazyFunction(lambda: date.today() - timedelta(days=1))
    category = "Food"
