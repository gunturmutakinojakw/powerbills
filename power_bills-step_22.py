# === Stage 22: Просмотр истории ===
# Project: PowerBills
def format_bill_history(bills: list, limit: int = 5) -> str:
    """Компактное представление истории счётов.

    Показывает последние limit записей в формате:
    Период | Тариф | Расход кВт·ч | Сумма ₽
    """
    if not bills:
        return "История пуста."

    display = bills[-limit:] if limit else bills
    header = f"{'Период':<12} | {'Тариф':<8} | {'Расход':>8} | {'Сумма':>8}"
    lines = [header, "-" * len(header)]

    for bill in display:
        period = bill.get("period", "н/д")
        tariff = bill.get("tariff", "н/д")
        usage = bill.get("usage", 0)
        amount = bill.get("amount", 0)
        lines.append(f"{period:<12} | {tariff:<8} | {usage:>8} | {amount:>8}")

    return "\n".join(lines)


class BillRecord:
    """Модель одной записи «счёт»."""

    def __init__(self, period, tariff, usage, amount):
        self.period = period
        self.tariff = tariff
        self.usage = usage
        self.amount = amount

    def as_dict(self):
        return {
            "period": self.period,
            "tariff": self.tariff,
            "usage": self.usage,
            "amount": self.amount,
        }

    def __repr__(self):
        return (
            f"BillRecord(period={self.period!r}, tariff={self.tariff!r}, "
            f"usage={self.usage}, amount={self.amount})"
        )


def format_bill_history_records(records: list, limit: int = 5) -> str:
    """Компактное представление истории счётов из объектов BillRecord."""
    if not records:
        return "История пуста."

    display = records[-limit:] if limit else records
    header = f"{'Период':<12} | {'Тариф':<8} | {'Расход':>8} | {'Сумма':>8}"
    lines = [header, "-" * len(header)]

    for record in display:
        period = getattr(record, "period", "н/д")
        tariff = getattr(record, "tariff", "н/д")
        usage = getattr(record, "usage", 0)
        amount = getattr(record, "amount", 0)
        lines.append(f"{period:<12} | {tariff:<8} | {usage:>8} | {amount:>8}")

    return "\n".join(lines)


def summarize_tariff(bills: list) -> dict:
    """Агрегирует тарифы по истории счетов."""
    tariffs = {}
    for bill in bills:
        tariff = bill.get("tariff", "н/д")
        tariffs[tariff] = tariffs.get(tariff, 0)
