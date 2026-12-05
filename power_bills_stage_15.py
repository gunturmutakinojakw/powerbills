# === Stage 15: Поиск дубликатов ===
# Project: PowerBills
def normalize_period(period):
    if period is None:
        return ""
    text = str(period).strip().lower()
    tokens = text.replace(".", "/").replace(",", "/").split("/")
    if len(tokens) == 2:
        try:
            start, end = tokens
            return f"{int(start)}_{int(end)}"
        except ValueError:
            return text
    return text


def normalize_tariff(tariff):
    if tariff is None:
        return ""
    return str(tariff).strip().lower().replace(".", "").replace(",", "").replace(" ", "")


def normalize_consumption(consumption):
    if consumption is None:
        return ""
    text = str(consumption).strip().replace(".", "").replace(",", ".")
    try:
        value = float(text)
        return f"{value:.4f}"
    except ValueError:
        return text


def normalize_amount(amount):
    if amount is None:
        return ""
    text = str(amount).strip().replace(".", "").replace(",", ".")
    try:
        value = float(text)
        return f"{value:.4f}"
    except ValueError:
        return text


def normalize_record(record):
    return (
        normalize_period(record.get("period")),
        normalize_tariff(record.get("tariff")),
        normalize_consumption(record.get("consumption")),
        normalize_amount(record.get("amount")),
    )


def normalize_key(record):
    return normalize_record(record)


def find_duplicates(records):
    if not records:
        return []
    normalized = [normalize_key(record) for record in records]
    grouped = {}
    for index, key in enumerate(normalized):
        grouped.setdefault(key, []).append(index)
    duplicates = []
    for indices in grouped.values():
        if len(indices) > 1:
            duplicates.extend(indices)
    return duplicates


def find_duplicate_groups(records):
    if not records:
        return []
    normalized = [normalize_key(record) for record in records]
    grouped = {}
    for index, key in enumerate(normalized):
        grouped.setdefault(key, []).append(index)
    groups = []
    for indices in grouped.values():
        if len(indices) > 1:
            groups.append([records[index] for index in indices])
    return groups


def find_duplicate_indices(records):
    if not records:
        return []
    normalized = [normalize_key(record) for record in records]
    grouped = {}
    for index, key in enumerate(normalized):
        grouped.setdefault(key, []).append(index)
    return [index for indices in grouped.values() if len(indices) > 1 for index in indices]
