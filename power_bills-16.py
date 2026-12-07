# === Stage 16: Слияние записей ===
# Project: PowerBills
from __future__ import annotations


class FieldSelector:
    """Помогает выбрать победителя для одного поля двух счетов."""

    def __init__(self, field: str, strategy: str = "first") -> None:
        self.field = field
        self.strategy = strategy

    def choose(self, first: dict, second: dict):
        if self.strategy == "first":
            return first.get(self.field)
        if self.strategy == "second":
            return second.get(self.field)
        if self.strategy == "sum":
            return first.get(self.field, 0) + second.get(self.field, 0)
        if self.strategy == "average":
            return (first.get(self.field, 0) + second.get(self.field, 0)) / 2
        if self.strategy == "max":
            return max(first.get(self.field, 0), second.get(self.field, 0))
        if self.strategy == "min":
            return min(first.get(self.field, 0), second.get(self.field, 0))
        raise ValueError(f"Неизвестная стратегия: {self.strategy}")


class RecordMerger:
    """Объединяет две записи «счёт» с выбором победителя для каждого поля."""

    def __init__(self, selectors: list[FieldSelector]) -> None:
        self.selectors = selectors

    def merge(self, first: dict, second: dict) -> dict:
        result = {}
        for selector in self.selectors:
            result[selector.field] = selector.choose(first, second)
        return result


if __name__ == "__main__":
    first = {"период": "2024-01", "тариф": "дневной", "расход": 120, "сумма": 600}
    second = {"период": "2024-02", "тариф": "ночной", "расход": 90, "сумма": 450}

    selectors = [
        FieldSelector("период", strategy="first"),
        FieldSelector("тариф", strategy="second"),
        FieldSelector("расход", strategy="sum"),
        FieldSelector("сумма", strategy="average"),
    ]

    merger = RecordMerger(selectors)
    merged = merger.merge(first, second)
    print(merged)
