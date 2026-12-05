# === Stage 15: История изменений ===
# Project: BrewLog
import datetime


class BrewSession:
    """Варка со списком истории изменений плотности и даты."""

    def __init__(self, name, style, volume, date):
        self.name = name
        self.style = style
        self.volume = volume
        self.date = date
        self.densities = []
        self.changes = []

    def add_density(self, value, note=""):
        record = {
            "value": value,
            "note": note,
            "changed_at": datetime.datetime.now().isoformat(),
        }
        self.densities.append(record)
        self.changes.append(record)

    def add_density(self, value, note=""):
        record = {
            "value": value,
            "note": note,
            "changed_at": datetime.datetime.now().isoformat(),
        }
        self.densities.append(record)
        self.changes.append(record)

    def get_history(self):
        return list(self.changes)

    def get_density(self):
        if not self.densities:
            return None
        return self.densities[-1]["value"]

    def __str__(self):
        return f"{self.name} ({self.style}, {self.volume} л, {self.date})"
