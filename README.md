# Expense Tracker API

Django REST API for tracking user expenses with category summaries and date range filtering.

## Features

- **Complete CRUD API** for expenses
- **Date range filtering** - get expenses within specific dates
- **Category summaries** - monthly expense totals by category
- **Comprehensive validation** - positive amounts, no future dates
- **Pagination** - 20 items per page
- **Interactive API docs** - Swagger UI with drf-spectacular
- **High test coverage** - 94% with pytest and factory-boy
- **Code quality** - ruff linting with pre-commit hooks

## Tech Stack

- Python 3.13
- Django 5.2
- Django REST Framework 3.16
- SQLite (database)
- drf-spectacular (API documentation)
- pytest + factory-boy (testing)
- ruff (linting & formatting)
- uv (package management)

## Quick Start

### 1. Install dependencies

**With uv (recommended):**
```bash
uv sync --all-extras
```

**Or with pip:**
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

### 2. Set up environment

```bash
cp .env.example .env
```

### 3. Run migrations

```bash
uv run python manage.py migrate
```

### 4. Create admin user (optional)

```bash
uv run python manage.py createsuperuser
```

### 5. Start server

```bash
uv run python manage.py runserver
```

### 6. Access the API

- **Swagger UI**: http://localhost:8000/api/docs/
- **Admin Panel**: http://localhost:8000/admin/
- **API Root**: http://localhost:8000/api/

## API Endpoints

### Expenses CRUD

```
GET    /api/expenses/          List all expenses (paginated)
POST   /api/expenses/          Create new expense
GET    /api/expenses/{id}/     Retrieve expense details
PUT    /api/expenses/{id}/     Update expense (full)
PATCH  /api/expenses/{id}/     Update expense (partial)
DELETE /api/expenses/{id}/     Delete expense
```

### Custom Endpoints

**Filter by date range:**
```
GET /api/expenses/by-date-range/?user_id=1&start_date=2025-01-01&end_date=2025-01-31
```

**Monthly category summary:**
```
GET /api/expenses/category-summary/?user_id=1&month=2025-01
```

Response:
```json
{
  "user_id": 1,
  "month": "2025-01",
  "summary": {
    "Food": "250.50",
    "Travel": "150.00",
    "Utilities": "100.25"
  },
  "total": "500.75"
}
```

### Users

```
GET /api/users/          List all users
GET /api/users/{id}/     Retrieve user details
```

## Example Usage

### Create Expense

```bash
curl -X POST http://localhost:8000/api/expenses/ \
  -H "Content-Type: application/json" \
  -d '{
    "user": 1,
    "title": "Grocery shopping",
    "amount": "150.50",
    "date": "2025-10-22",
    "category": "Food"
  }'
```

### Get Expenses by Date Range

```bash
curl "http://localhost:8000/api/expenses/by-date-range/?user_id=1&start_date=2025-10-01&end_date=2025-10-31"
```

### Get Category Summary

```bash
curl "http://localhost:8000/api/expenses/category-summary/?user_id=1&month=2025-10"
```

## Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage report
uv run pytest --cov

# Run specific test file
uv run pytest apps/expenses/tests/test_views.py
```

Current test coverage: **94%**

## Code Quality

```bash
# Check code style
uv run ruff check .

# Auto-fix issues
uv run ruff check --fix .

# Format code
uv run ruff format .

# Install pre-commit hooks
uv run pre-commit install
```

## Validation Rules

- **Amount**: Must be greater than 0
- **Date**: Cannot be in the future
- **Category**: Must be one of: "Food", "Travel", "Utilities"
- **User**: Must exist in the database

## Project Structure

```
expense_tracker/
├── apps/
│   ├── expenses/          # Expense tracking app
│   │   ├── models.py      # Expense model with validators
│   │   ├── serializers.py # DRF serializers
│   │   ├── views.py       # ViewSet with custom actions
│   │   ├── admin.py       # Admin configuration
│   │   └── tests/         # Test suite
│   └── users/             # User management app
├── config/                # Django project settings
│   ├── settings.py
│   └── urls.py
├── .env.example           # Environment variables template
├── pyproject.toml         # Dependencies & tool config
└── manage.py
```

## What's Implemented

All core requirements:
- ✅ User and Expense models
- ✅ Complete CRUD for expenses
- ✅ Date range filtering endpoint
- ✅ Category summary endpoint
- ✅ Validation (positive amounts, no future dates)
- ✅ Comprehensive test suite
- ✅ API documentation (Swagger)
- ✅ Admin interface
- ✅ Code quality tools

## Notes

- Uses SQLite for simplicity (production-ready for PostgreSQL)
- No authentication required (as per requirements)
- Includes database indexes for performance
- Query optimization with `select_related()`
- Type hints throughout codebase
