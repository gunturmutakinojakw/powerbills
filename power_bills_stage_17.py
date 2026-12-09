# === Stage 17: Массовое обновление ===
# Project: PowerBills
from dataclasses import dataclass, field
from typing import List, Callable, Optional, Tuple


@dataclass
class PowerBill:
    period: str
    tariff: float
    usage: float
    amount: float = field(init=False)

    def __post_init__(self) -> None:
        self.amount = self.tariff * self.usage


@dataclass
class Payment:
    bill_id: str
    amount: float
    date: str


BillFilter = Callable[[PowerBill], bool]


def preview_changes(
    bills: List[PowerBill],
    filter_: BillFilter,
    new_tariff: float,
) -> Tuple[List[PowerBill], List[Tuple[str, float, float]]]:
    targets = [bill for bill in bills if filter_(bill)]
    if not targets:
        return [], []
    changes = [
        (bill.period, bill.tariff, new_tariff) for bill in targets
    ]
    for bill in targets:
        bill.tariff = new_tariff
        bill.amount = bill.tariff * bill.usage
    return targets, changes


def apply_payment(bills: List[PowerBill], payment: Payment) -> None:
    for bill in bills:
        if bill.period == payment.bill_id:
            bill.amount -= payment.amount
            break


def generate_report(
    bills: List[PowerBill],
    payments: List[Payment],
) -> str:
    total = sum(bill.amount for bill in bills)
    paid = sum(payment.amount for payment in payments)
    lines = [
        "Отчёт PowerBills",
        f"Счётный период: {bills[0].period if bills else '—'}",
        f"Всего счетов: {len(bills)}",
        f"Общая сумма: {total:.2f}",
        f"Получено: {paid:.2f}",
        f"К оплате: {total - paid:.2f}",
    ]
    return "\n".join(lines)
