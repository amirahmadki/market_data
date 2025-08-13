from django.db import models

class EquityIndexMaster(models.Model):
    ticker_name = models.CharField(max_length=50)
    issue_date = models.DateField()
    maturity_date = models.DateField()

    def __str__(self):
        return self.ticker_name

class EquityIndexMarket(models.Model):
    equity_index = models.ForeignKey(EquityIndexMaster, on_delete=models.CASCADE, related_name='market_data')
    last_update_date = models.DateField()
    px_mid = models.DecimalField(max_digits=15, decimal_places=4)
    px_last = models.DecimalField(max_digits=15, decimal_places=4)
    px_last_eod = models.DecimalField(max_digits=15, decimal_places=4)

    def __str__(self):
        return f"{self.equity_index.ticker_name} - {self.last_update_date}"

class BondIndexMaster(models.Model):
    ticker_name = models.CharField(max_length=50)
    issue_date = models.DateField()
    maturity_date = models.DateField()

    def __str__(self):
        return self.ticker_name

class BondIndexMarket(models.Model):
    bond_index = models.ForeignKey(BondIndexMaster, on_delete=models.CASCADE, related_name='market_data')
    last_update_date = models.DateField()
    px_mid = models.DecimalField(max_digits=15, decimal_places=4)
    px_last = models.DecimalField(max_digits=15, decimal_places=4)
    px_last_eod = models.DecimalField(max_digits=15, decimal_places=4)

    def __str__(self):
        return f"{self.bond_index.ticker_name} - {self.last_update_date}"


class RateIndexMaster(models.Model):
    ticker_name = models.CharField(max_length=50)
    issue_date = models.DateField()
    maturity_date = models.DateField()

    def __str__(self):
        return self.ticker_name
