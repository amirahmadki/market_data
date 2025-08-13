# indices/tests/test_equity_index_market.py
from decimal import Decimal
import datetime as dt
from django.test import TestCase
from indices.models import EquityIndexMaster, EquityIndexMarket


class EquityIndexMarketTest(TestCase):
    def setUp(self):
        # Parent row
        self.issue_date = dt.date(2020, 1, 1)
        self.maturity_date = dt.date(2030, 12, 31)
        self.master = EquityIndexMaster.objects.create(
            ticker_name="SPX",
            issue_date=self.issue_date,
            maturity_date=self.maturity_date,
        )

        # Common date for market rows
        self.d = dt.date(2025, 8, 12)

        # One initial market row
        self.mkt = EquityIndexMarket.objects.create(
            equity_index=self.master,
            last_update_date=self.d,
            px_mid=Decimal("5000.1234"),
            px_last=Decimal("5001.5678"),
            px_last_eod=Decimal("4999.0000"),
        )

    # ---------- CRUD ----------
    def test_create(self):
        row = EquityIndexMarket.objects.create(
            equity_index=self.master,
            last_update_date=self.d,
            px_mid=Decimal("100.1234"),
            px_last=Decimal("101.0000"),
            px_last_eod=Decimal("99.9999"),
        )
        self.assertIsNotNone(row.id)
        self.assertEqual(row.equity_index, self.master)
        self.assertEqual(row.last_update_date, self.d)
        self.assertEqual(row.px_mid, Decimal("100.1234"))
        self.assertEqual(row.px_last, Decimal("101.0000"))
        self.assertEqual(row.px_last_eod, Decimal("99.9999"))

    def test_read_by_pk(self):
        fetched = EquityIndexMarket.objects.get(pk=self.mkt.pk)
        self.assertEqual(fetched.px_last, Decimal("5001.5678"))

    def test_update_prices(self):
        self.mkt.px_last = Decimal("5002.0000")
        self.mkt.save(update_fields=["px_last"])
        self.mkt.refresh_from_db()
        self.assertEqual(self.mkt.px_last, Decimal("5002.0000"))

    def test_delete(self):
        pk = self.mkt.pk
        self.mkt.delete()
        self.assertFalse(EquityIndexMarket.objects.filter(pk=pk).exists())

    # ---------- Behaviors ----------
    def test_str(self):
        self.assertEqual(str(self.mkt), f"{self.master.ticker_name} - {self.d}")

    def test_reverse_relation_related_name_market_data(self):
        # related_name='market_data'
        EquityIndexMarket.objects.create(
            equity_index=self.master,
            last_update_date=self.d,
            px_mid=Decimal("1.0000"),
            px_last=Decimal("2.0000"),
            px_last_eod=Decimal("3.0000"),
        )
        self.assertEqual(self.master.market_data.count(), 2)
        vals = list(self.master.market_data.values_list("px_last", flat=True))
        self.assertIn(Decimal("5001.5678"), vals)
        self.assertIn(Decimal("2.0000"), vals)

    def test_decimal_quantized_to_4dp(self):
        row = EquityIndexMarket.objects.create(
            equity_index=self.master,
            last_update_date=self.d,
            px_mid=Decimal("123.456789"),
            px_last=Decimal("987.654321"),
            px_last_eod=Decimal("1.23456"),
        )
        row.refresh_from_db()
        self.assertEqual(row.px_mid, Decimal("123.4568"))
        self.assertEqual(row.px_last, Decimal("987.6543"))
        self.assertEqual(row.px_last_eod, Decimal("1.2346"))

    def test_cascade_delete_master_deletes_market(self):
        master_id = self.master.pk
        self.master.delete()
        self.assertFalse(EquityIndexMarket.objects.filter(equity_index_id=master_id).exists())


