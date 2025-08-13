# indices/tests/conftest.py
import datetime as dt
import pytest

import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "market_data.settings")
django.setup()

@pytest.fixture
def issue_date():
    return dt.date(2020, 1, 1)

@pytest.fixture
def maturity_date():
    return dt.date(2030, 12, 31)

@pytest.fixture
def today():
    return dt.date(2025, 8, 12)
