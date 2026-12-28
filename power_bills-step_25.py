# === Stage 25: Месячный отчёт ===
# Project: PowerBills
monthly_report.py

from collections import defaultdict


def summarize(bills):
    period = None
    total_consumption = 0.0
    total_amount = 0.0
    tariff_counts = defaultdict(int)
    for bill in bills:
        period = bill["period"]
        total_consumption += bill["consumption"]
        total_amount += bill["amount"]
        tariff_counts[bill["tariff"]] += 1
    return {
        "period": period,
        "bills_count": len(bills),
        "total_consumption": round(total_consumption, 2),
        "total_amount": round(total_amount, 2),
        "tariffs": dict(sorted(tariff_counts.items())),
    }


def compare_monthly(monthly, previous_monthly):
    def _diff(label, current, previous):
        if previous is None:
            return None
        return round(current - previous, 2)

    return {
        "period": monthly["period"],
        "period_previous": previous_monthly["period"],
        "bills_count": monthly["bills_count"],
        "bills_count_previous": previous_monthly["bills_count"],
        "bills_count_delta": _diff("bills_count_delta", monthly["bills_count"], previous_monthly["bills_count"]),
        "total_consumption": monthly["total_consumption"],
        "total_consumption_previous": previous_monthly["total_consumption"],
        "total_consumption_delta": _diff("total_consumption_delta", monthly["total_consumption"], previous_monthly["total_consumption"]),
        "total_amount": monthly["total_amount"],
        "total_amount_previous": previous_monthly["total_amount"],
        "total_amount_delta": _diff("total_amount_delta", monthly["total_amount"], previous_monthly["total_amount"]),
    }


def build_monthly_report(monthly, previous_monthly=None):
    report = summarize(monthly)
    if previous_monthly is not None:
        report["comparison"] = compare_monthly(report, summarize(previous_monthly))
    return report


if __name__ == "__main__":
    current = [
        {"period": "2024-06", "tariff": "day", "consumption": 120.5, "amount": 3615.0},
        {"period": "2024-06", "tariff": "night", "consumption": 80.0, "amount": 1600.0},
    ]
    previous = [
        {"period": "2024-05", "tariff": "day", "consumption": 100.0, "amount": 3000.0},
        {"period": "2024-05", "tariff": "night", "consumption": 70.0, "amount": 1400.0},
    ]
    print(build_monthly_report(current, previous))
