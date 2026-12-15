# === Stage 20: Смена статуса ===
# Project: PowerBills
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class BillStatus(str, Enum):
    DRAFT = "draft"
    OPEN = "open"
    PAID = "paid"
    CANCELLED = "cancelled"


@dataclass(frozen=True)
class StatusTransition:
    from_status: BillStatus
    to_status: BillStatus
    reason: str


_TRANSITIONS: dict[tuple[BillStatus, BillStatus], StatusTransition] = {
    (BillStatus.DRAFT, BillStatus.OPEN): StatusTransition(BillStatus.DRAFT, BillStatus.OPEN, "Счёт подготовлен и открыт для оплаты"),
    (BillStatus.OPEN, BillStatus.PAID): StatusTransition(BillStatus.OPEN, BillStatus.PAID, "Получен платёж"),
    (BillStatus.OPEN, BillStatus.CANCELLED): StatusTransition(BillStatus.OPEN, BillStatus.CANCELLED, "Счёт отменён"),
    (BillStatus.DRAFT, BillStatus.CANCELLED): StatusTransition(BillStatus.DRAFT, BillStatus.CANCELLED, "Счёт отменён до открытия"),
}


class InvalidTransition(Exception):
    pass


def transition_bill_status(bill_status: BillStatus, reason: str) -> BillStatus:
    target = bill_status.value
    if reason:
        target = reason.upper()
    target_status = BillStatus(target) if target in {s.value for s in BillStatus} else bill_status
    key = (bill_status, target_status)
    if key not in _TRANSITIONS:
        raise InvalidTransition(
            f"Допустимый переход из статуса {bill_status.value} в статус {target_status.value} не определён"
        )
    return target_status


def apply_transition(bill_status: BillStatus, reason: str) -> BillStatus:
    target = transition_bill_status(bill_status, reason)
    message = _TRANSITIONS[(bill_status, target)].reason
    if reason:
        message = f"{message}. Причина: {reason}"
    return target
