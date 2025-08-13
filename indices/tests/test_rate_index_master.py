# indices/tests/test_rate_index_master.py
import datetime as dt
from django.core.exceptions import ValidationError
from django.test import TestCase

# Adjust this import if your model lives elsewhere or has a different name.
from indices.models import RateIndexMaster


class RateIndexMasterTest(TestCase):
    def setUp(self):
        self.issue_date = dt.date(2020, 1, 1)
        self.maturity_date = dt.date(2030, 12, 31)
        self.obj = RateIndexMaster.objects.create(
            ticker_name="USRATE",
            issue_date=self.issue_date,
            maturity_date=self.maturity_date,
        )

    # ---------- CRUD ----------
    def test_create(self):
        o = RateIndexMaster.objects.create(
            ticker_name="EURRATE",
            issue_date=self.issue_date,
            maturity_date=self.maturity_date,
        )
        self.assertIsNotNone(o.id)
        self.assertEqual(o.ticker_name, "EURRATE")
        self.assertEqual(o.issue_date, self.issue_date)
        self.assertEqual(o.maturity_date, self.maturity_date)

    def test_read_by_pk(self):
        fetched = RateIndexMaster.objects.get(pk=self.obj.pk)
        self.assertEqual(fetched.ticker_name, "USRATE")

    def test_update(self):
        rows = RateIndexMaster.objects.filter(pk=self.obj.pk).update(
            ticker_name="USRATE_10Y"
        )
        self.assertEqual(rows, 1)
        self.obj.refresh_from_db()
        self.assertEqual(self.obj.ticker_name, "USRATE_10Y")

        # instance update
        self.obj.ticker_name = "USRATE"
        self.obj.save(update_fields=["ticker_name"])
        self.obj.refresh_from_db()
        self.assertEqual(self.obj.ticker_name, "USRATE")

    def test_delete(self):
        pk = self.obj.pk
        self.obj.delete()
        self.assertFalse(RateIndexMaster.objects.filter(pk=pk).exists())

    # ---------- Behaviors ----------
    def test_str(self):
        self.assertEqual(str(self.obj), "USRATE")

    def test_ticker_max_length_boundary(self):
        name_50 = "X" * 50  # assuming models.CharField(max_length=50)
        o = RateIndexMaster.objects.create(
            ticker_name=name_50,
            issue_date=self.issue_date,
            maturity_date=self.maturity_date,
        )
        self.assertEqual(o.ticker_name, name_50)

    def test_required_fields_validation(self):
        m = RateIndexMaster(
            # ticker_name missing
            issue_date=self.issue_date,
            # maturity_date missing
        )
        with self.assertRaises(ValidationError) as ctx:
            m.full_clean()
        msg = str(ctx.exception)
        self.assertIn("ticker_name", msg)
        self.assertIn("maturity_date", msg)
