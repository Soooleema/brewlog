# === Stage 16: Просмотр истории ===
# Project: BrewLog
from datetime import date


class Brew:
    def __init__(self, name, style, volume, date):
        self.name = name
        self.style = style
        self.volume = volume
        self.date = date

    def history(self):
        return self.__str__()

    def __str__(self):
        return (
            f"Варка: {self.name}\n"
            f"Стиль: {self.style}\n"
            f"Объём: {self.volume} л\n"
            f"Дата: {self.date}"
        )


class DensityReading:
    def __init__(self, brew, date, gravity):
        self.brew = brew
        self.date = date
        self.gravity = gravity

    def __str__(self):
        return (
            f"Замер {self.date}: "
            f"плотность {self.gravity} для {self.brew.name}"
        )
