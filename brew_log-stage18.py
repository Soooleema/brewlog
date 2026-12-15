# === Stage 18: Расчёт крепости ===
# Project: BrewLog
from datetime import date


class Fermentation:
    def __init__(self, name, style, volume, date, original_gravity, final_gravity):
        self.name = name
        self.style = style
        self.volume = volume
        self.date = date
        self.original_gravity = original_gravity
        self.final_gravity = final_gravity


def calculate_abv(original_gravity, final_gravity):
    abv = (original_gravity - final_gravity) * 131.25
    return round(abv, 2)


def calculate_attenuation(original_gravity, final_gravity):
    if original_gravity == 0:
        raise ValueError("Начальная плотность не может быть нулевой")
    apparent_attenuation = (original_gravity - final_gravity) / original_gravity
    return round(apparent_attenuation * 100, 2)


def calculate_final_volume(original_volume, attenuation):
    if attenuation == 0:
        raise ValueError("Аттенюация не должна быть нулевой")
    final_volume = original_volume * (1 - attenuation)
    return round(final_volume, 2)


def display_brew_details(brew):
    print("=== Детали варки ===")
    print(f"Название: {brew.name}")
    print(f"Стиль: {brew.style}")
    print(f"Объём: {brew.volume} литров")
    print(f"Дата: {brew.date}")
    print(f"Начальная плотность: {brew.original_gravity}")
    print(f"Конечная плотность: {brew.final_gravity}")
    abv = calculate_abv(brew.original_gravity, brew.final_gravity)
    print(f"Крепость (ABV): {abv}%")
    attenuation = calculate_attenuation(brew.original_gravity, brew.final_gravity)
    print(f"Аттенюация: {attenuation}%")
    print("=" * 25)


if __name__ == "__main__":
    test_brew = Fermentation(
        name="Stout Porter",
        style="Stout",
        volume=20.0,
        date=date(2023, 10, 15),
        original_gravity=1.060,
        final_gravity=1.012,
    )
    display_brew_details(test_brew)
