# === Stage 27: Аномальные значения ===
# Project: PowerBills
powerbills_anomalies.py

from statistics import mean, pstdev

# Порог в долях стандартного отклонения, превышение которого
# считается признаком аномального значения поля «счёт».
ANOMALY_THRESHOLD = 3.0


def is_anomaly(value, values):
    """
    Возвращает True, если числовое значение поля «счёт»
    статистически отличается от остальных в выборке.

    Метод: абсолютное отклонение от среднего, выраженное в
    единицах стандартного отклонения (z-score), сравнивается
    с ANOMALY_THRESHOLD.
    """
    if len(values) < 2:
        return False

    avg = mean(values)
    std = pstdev(values)
    if std == 0:
        return False

    return abs(value - avg) / std >= ANOMALY_THRESHOLD


def find_anomalies(values):
    """
    Возвращает список индексов аномальных значений в переданном
    списке показаний поля «счёт».
    """
    return [i for i, value in enumerate(values) if is_anomaly(value, values)]
