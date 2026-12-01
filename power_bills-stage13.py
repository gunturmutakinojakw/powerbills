# === Stage 13: Группировка ===
# Project: PowerBills
def group_bills_by_tariff(bills):
    groups = {}
    for bill in bills:
        tariff = bill.get("тариф")
        if tariff not in groups:
            groups[tariff] = []
        groups[tariff].append(bill)
    return groups


def count_bills_per_tariff(bills):
    counts = {}
    for bill in bills:
        tariff = bill.get("тариф")
        counts[tariff] = counts.get(tariff, 0) + 1
    return counts


def group_and_count(bills):
    groups = group_bills_by_tariff(bills)
    result = {}
    for tariff, group in groups.items():
        result[tariff] = {
            "количество": len(group),
            "счета": group,
        }
    return result


def summarize(bills):
    counts = count_bills_per_tariff(bills)
    return dict(sorted(counts.items()))


def main():
    sample_bills = [
        {"период": "2024-01", "тариф": "дневной", "расход": 10, "сумма": 500},
        {"период": "2024-01", "тариф": "ночной", "расход": 5, "сумма": 250},
        {"период": "2024-02", "тариф": "дневной", "расход": 12, "сумма": 600},
        {"период": "2024-02", "тариф": "дневной", "расход": 8, "сумма": 400},
        {"период": "2024-03", "тариф": "ночной", "расход": 7, "сумма": 350},
    ]

    grouped = group_and_count(sample_bills)
    for tariff, data in grouped.items():
        print(f"Тариф: {tariff}, Счетов: {data['количество']}")


if __name__ == "__main__":
    main()
