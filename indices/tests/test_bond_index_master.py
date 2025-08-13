import datetime as dt
from django.core.exceptions import ValidationError
from django.test import TestCase
from indices.models import BondIndexMaster


class BondIndexMasterTest(TestCase):
    def setUp(self):
        self.issue_date = dt.date(2020, 1, 1)
        self.maturity_date = dt.date(2030, 12, 31)
        self.obj = BondIndexMaster.objects.create(
            ticker_name="USBOND",
            issue_date=self.issue_date,
            maturity_date=self.maturity_date,
        )

    # ---- CRUD ----
    def test_create(self):
        o = BondIndexMaster.objects.create(
            ticker_name="GBOND",
            issue_date=self.issue_date,
            maturity_date=self.maturity_date,
        )
        self.assertIsNotNone(o.id)
        self.assertEqual(o.ticker_name, "GBOND")

    def test_read_by_pk(self):
        fetched = BondIndexMaster.objects.get(pk=self.obj.pk)
        self.assertEqual(fetched.ticker_name, "USBOND")

    def test_update(self):
        rows = BondIndexMaster.objects.filter(pk=self.obj.pk).update(ticker_name="USBOND_10Y")
        self.assertEqual(rows, 1)
        self.obj.refresh_from_db()
        self.assertEqual(self.obj.ticker_name, "USBOND_10Y")

    def test_delete(self):
        pk = self.obj.pk
        self.obj.delete()
        self.assertFalse(BondIndexMaster.objects.filter(pk=pk).exists())

    # ---- Behaviors ----
    def test_str(self):
        self.assertEqual(str(self.obj), "USBOND")

    def test_ticker_max_length_boundary(self):
        name = "X" * 50  # max_length=50
        o = BondIndexMaster.objects.create(
            ticker_name=name,
            issue_date=self.issue_date,
            maturity_date=self.maturity_date,
        )
        self.assertEqual(o.ticker_name, name)

    def test_required_fields_validation(self):
        m = BondIndexMaster(
            # ticker_name missing
            issue_date=self.issue_date,
            # maturity_date missing
        )
        with self.assertRaises(ValidationError) as ctx:
            m.full_clean()
        msg = str(ctx.exception)
        self.assertIn("ticker_name", msg)
        self.assertIn("maturity_date", msg)
