# === Stage 17: Скользящее среднее ===
# Project: BrewLog
from datetime import datetime


def sliding_mean(values, window):
    if window <= 0:
        raise ValueError("окно должно быть положительным")
    if not values:
        return None
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        chunk = values[start:i + 1]
        result.append(sum(chunk) / len(chunk))
    return result


class SlidingMeanCalculator:
    def __init__(self, values, window=3):
        self.values = list(values)
        self.window = window

    def calculate(self):
        return sliding_mean(self.values, self.window)


def attach_sliding_mean(brews, field, window=3):
    brews_with_mean = []
    for brew in brews:
        history = [b.get(field) for b in brews if b.get(field) is not None]
        mean = sliding_mean(history, window)
        brew[f"{field}_sliding_mean"] = mean
        brew[f"{field}_sliding_mean_history"] = mean
        brews_with_mean.append(brew)
    return brews_with_mean


if __name__ == "__main__":
    sample = [
        {"name": "IPA", "gravity": 1.050},
        {"name": "Stout", "gravity": 1.040},
        {"name": "Lager", "gravity": 1.030},
    ]
    for brew in attach_sliding_mean(sample, "gravity", window=2):
        print(brew)
