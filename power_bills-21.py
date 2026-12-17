# === Stage 21: История изменений ===
# Project: PowerBills
class ChangeRecord:
    def __init__(self, field, old_value, new_value, note=""):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.note = note

    def to_dict(self):
        return {
            "field": self.field,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "note": self.note,
        }

    def __repr__(self):
        return (
            f"ChangeRecord(field={self.field!r}, "
            f"old={self.old_value!r}, new={self.new_value!r}, "
            f"note={self.note!r})"
        )


class Account:
    def __init__(self, period, tariff, consumption, amount):
        self.period = period
        self.tariff = tariff
        self.consumption = consumption
        self.amount = amount
        self.changes = []

    def set_period(self, value, note=""):
        old = self.period
        self.period = value
        self.changes.append(
            ChangeRecord("period", old, value, note)
        )

    def set_tariff(self, value, note=""):
        old = self.tariff
        self.tariff = value
        self.changes.append(
            ChangeRecord("tariff", old, value, note)
        )

    def set_consumption(self, value, note=""):
        old = self.consumption
        self.consumption = value
        self.changes.append(
            ChangeRecord("consumption", old, value, note)
        )

    def set_amount(self, value, note=""):
        old = self.amount
        self.amount = value
        self.changes.append(
            ChangeRecord("amount", old, value, note)
        )

    def get_changes(self):
        return list(self.changes)

    def to_dict(self):
        return {
            "period": self.period,
            "tariff": self.tariff,
            "consumption": self.consumption,
            "amount": self.amount,
            "changes": [c.to_dict() for c in self.changes],
        }


def build_sample():
    account = Account("2024-01", 5.4, 120.5, 650.7)
    account.set_period("2024-02", note="смена периода")
    account.set_tariff(5.7, note="новый тариф")
    account.set_consumption(135.0, note="обновление показаний")
    account.set_amount(750.0, note="пересчёт суммы")
    return account


if __name__ == "__main__":
    account = build_sample()
    print(account.to_dict())
