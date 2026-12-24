# === Stage 23: Общая сводка ===
# Project: PowerBills
from collections import Counter
from datetime import datetime


class PowerBillsSummary:
    """Сводка по всем «счёт»: общее количество, распределение по «тариф» и самые свежие записи."""

    def __init__(self, accounts):
        self._accounts = accounts or []

    @property
    def accounts(self):
        return self._accounts

    @property
    def count(self):
        return len(self._accounts)

    @property
    def tariff_distribution(self):
        return dict(Counter(account.tariff for account in self._accounts))

    @property
    def most_recent(self):
        if not self._accounts:
            return []
        return sorted(self._accounts, key=self._period, reverse=True)[:5]

    @property
    def oldest(self):
        if not self._accounts:
            return []
        return sorted(self._accounts, key=self._period)[:5]

    @staticmethod
    def _period(account):
        return account.period if isinstance(account.period, datetime) else account.period


def summarize(accounts):
    return PowerBillsSummary(accounts)


if __name__ == "__main__":
    sample = [
        {"period": "2024-01-15", "tariff": "day", "consumption": 120, "amount": 600},
        {"period": "2024-01-20", "tariff": "night", "consumption": 80, "amount": 320},
        {"period": "2024-02-10", "tariff": "day", "consumption": 150, "amount": 750},
    ]
    summary = summarize(sample)
    print("Всего счетов:", summary.count)
    print("Распределение по тарифам:", summary.tariff_distribution)
    print("Самые свежие:", summary.most_recent)
