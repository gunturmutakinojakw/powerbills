# === Stage 24: Недельный отчёт ===
# Project: PowerBills
def format_powerbill_report(accounts, payments):
    """Формирует недельный отчёт по счётам и платежам в виде текстовой таблицы.

    Считывает данные из CSV-файлов и выводит сводку за текущую неделю.
    """
    import csv
    from datetime import datetime

    def read_accounts(filename):
        accounts = []
        with open(filename, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                accounts.append({
                    'period': row['period'],
                    'tariff': row['tariff'],
                    'consumption': float(row['consumption']),
                    'amount': float(row['amount']),
                })
        return accounts

    def read_payments(filename):
        payments = []
        with open(filename, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                payments.append({
                    'date': row['date'],
                    'account': row['account'],
                    'amount': float(row['amount']),
                })
        return payments

    today = datetime.now()
    week_start = today - __import__('datetime').timedelta(days=today.weekday())

    week_accounts = [a for a in accounts if week_start <= datetime.strptime(a['period'], '%Y-%m-%d') < week_start + __import__('datetime').timedelta(days=7)]
    week_payments = [p for p in payments if week_start <= datetime.strptime(p['date'], '%Y-%m-%d') < week_start + __import__('datetime').timedelta(days=7)]

    total_consumption = sum(a['consumption'] for a in week_accounts)
    total_amount = sum(a['amount'] for a in week_accounts)
    total_paid = sum(p['amount'] for p in week_payments)
    balance = total_amount - total_paid

    header = f"Отчёт за неделю с {week_start.strftime('%d.%m.%Y')} по {week_start.strftime('%d.%m.%Y')}:\n"
    lines = [header]
    lines.append(f"Количество счетов: {len(week_accounts)}\n")
    lines.append(f"Общий расход: {total_consumption:.2f} кВт*ч\n")
    lines.append(f"Общая сумма: {total_amount:.2f} руб.\n")
    lines.append(f"Сумма оплат: {total_paid:.2f} руб.\n")
    lines.append(f"Баланс: {balance:.2f} руб.\n")
    lines.append("-" * 40 + "\n")

    if week_accounts:
        lines.append(f"{'Период':<12}{'Тариф':<10}{'Расход':<12}{'Сумма':<12}")
        lines.append("-" * 40)
        for account in week_accounts:
            lines.append(f"{account['period']:<12}{account['tariff']:<10}{account['consumption']:<12.2f}{account['amount']:<12.2f}")
        lines.append("")

    if week_payments:
        lines.append(f"{'Дата':<12}{'Счёт':<10}{'Сумма':<12}")
        lines.append("-" * 40)
        for payment in week_payments:
            lines.append(f"{payment['date']:<12}{payment['account']:<10}{payment['amount']:<12.2f}")
        lines.append("")

    return "\n".join(lines)


if __name__ == '__main__':
    accounts = read_accounts('accounts.csv')
    payments = read_payments('payments.csv')
    report = format_powerbill_report(accounts, payments)
    print(report)
