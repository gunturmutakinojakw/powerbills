# === Stage 19: Статусы записей ===
# Project: PowerBills
import enum


class BillStatus(enum.Enum):
    DRAFT = "draft"
    ISSUED = "issued"
    PAID = "paid"
    CANCELED = "canceled"


TRANSITIONS = {
    BillStatus.DRAFT: {BillStatus.ISSUED, BillStatus.CANCELED},
    BillStatus.ISSUED: {BillStatus.PAID, BillStatus.CANCELED},
    BillStatus.PAID: set(),
    BillStatus.CANCELED: set(),
}


def set_status(bill, status):
    if status not in TRANSITIONS.get(bill.status, set()):
        raise ValueError(f"Недопустимый переход из статуса {bill.status.value}")
    bill.status = status


class Bill:
    def __init__(self, period, tariff, consumption, amount, status=BillStatus.DRAFT):
        self.period = period
        self.tariff = tariff
        self.consumption = consumption
        self.amount = amount
        self.status = status

    def pay(self):
        set_status(self, BillStatus.PAID)

    def cancel(self):
        set_status(self, BillStatus.CANCELED)

    def __repr__(self):
        return f"Bill(status={self.status.value}, amount={self.amount})"
