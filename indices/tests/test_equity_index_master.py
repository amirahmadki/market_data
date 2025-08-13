# indices/tests/test_equity_index_master.py
import datetime as dt
import pytest
from django.core.exceptions import ValidationError
from indices.models import EquityIndexMaster

pytestmark = pytest.mark.django_db

# ---------- Fixtures ----------
@pytest.fixture
def issue_date():
    return dt.date(2020, 1, 1)

@pytest.fixture
def maturity_date():
    return dt.date(2030, 12, 31)

@pytest.fixture
def eq_master(issue_date, maturity_date):
    return EquityIndexMaster.objects.create(
        ticker_name="SPX",
        issue_date=issue_date,
        maturity_date=maturity_date,
    )


# ---------- CRUD ----------
def test_create_equity_index_master(issue_date, maturity_date):
    obj = EquityIndexMaster.objects.create(
        ticker_name="NDX",
        issue_date=issue_date,
        maturity_date=maturity_date,
    )
    assert obj.id is not None
    assert obj.ticker_name == "NDX"
    assert obj.issue_date == issue_date
    assert obj.maturity_date == maturity_date


def test_read_equity_index_master_by_pk(eq_master):
    fetched = EquityIndexMaster.objects.get(pk=eq_master.pk)
    assert fetched.ticker_name == "SPX"


def test_filter_case_insensitive(eq_master):
    qs = EquityIndexMaster.objects.filter(ticker_name="SPX")
    assert qs.count() > 1


def test_update_ticker_name(eq_master):
    # via queryset update
    updated = EquityIndexMaster.objects.filter(pk=eq_master.pk).update(ticker_name="SPX500")
    assert updated == 1
    eq_master.refresh_from_db()
    assert eq_master.ticker_name == "SPX500"

    # via instance save
    eq_master.ticker_name = "SPX"
    eq_master.save(update_fields=["ticker_name"])
    eq_master.refresh_from_db()
    assert eq_master.ticker_name == "SPX"


def test_delete_equity_index_master(eq_master):
    pk = eq_master.pk
    eq_master.delete()
    assert not EquityIndexMaster.objects.filter(pk=pk).exists()


# ---------- Behaviors ----------
def test_str_returns_ticker_name(eq_master):
    assert str(eq_master) == "SPX"


def test_ticker_name_max_length_boundary(issue_date, maturity_date):
    # max_length = 50 should accept exactly 50 chars
    name_50 = "X" * 50
    obj = EquityIndexMaster.objects.create(
        ticker_name=name_50,
        issue_date=issue_date,
        maturity_date=maturity_date,
    )
    assert obj.ticker_name == name_50


def test_required_fields_validation(issue_date):
    """
    Validate required fields using full_clean (model-level validation).
    CharField(blank=False), DateField(blank=False) should error if missing.
    """
    m = EquityIndexMaster(
        # ticker_name missing
        issue_date=issue_date,
        # maturity_date missing
    )
    with pytest.raises(ValidationError) as exc:
        m.full_clean()

    # Ensure both fields are reported
    msg = str(exc.value)
    assert "ticker_name" in msg
    assert "maturity_date" in msg
