# === Stage 26: Скользящее среднее ===
# Project: PowerBills
from statistics import mean


def calculate_rolling_average(values, window):
    if window <= 0:
        raise ValueError("window должен быть положительным числом")
    if len(values) < window:
        raise ValueError("слишком мало значений для заданного окна")
    averages = []
    for i in range(len(values) - window + 1):
        chunk = values[i:i + window]
        averages.append(mean(chunk))
    return averages


def calculate_rolling_average_with_overlap(values, window):
    if window <= 0:
        raise ValueError("window должен быть положительным числом")
    if len(values) < window:
        raise ValueError("слишком мало значений для заданного окна")
    averages = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        chunk = values[start:i + 1]
        averages.append(mean(chunk))
    return averages


def smooth_consumption(readings, window):
    return calculate_rolling_average(readings, window)


def predict_next_reading(current_average, trend, window):
    return current_average + trend * window
