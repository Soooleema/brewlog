# === Stage 14: Массовое обновление ===
# Project: BrewLog
from typing import List, Dict, Optional, Callable


class Brew:
    """Варка: название, стиль, объём, дата."""

    def __init__(self, name: str, style: str, volume: float, date: str) -> None:
        self.name = name
        self.style = style
        self.volume = volume
        self.date = date

    def __repr__(self) -> str:
        return f"Brew(name={self.name!r}, style={self.style!r}, volume={self.volume}, date={self.date!r})"


def _parse_condition(expr: str) -> Callable[[Brew], bool]:
    """Парсит строковое условие в функцию-предикат по полям Brew."""
    expr = expr.strip()
    if not expr:
        raise ValueError("Пустое условие")
    parts = expr.split("==")
    if len(parts) != 2:
        raise ValueError(f"Неверное условие: {expr!r}")
    field, value = parts[0].strip(), parts[1].strip()
    field_map = {"name": "name", "style": "style", "volume": "volume", "date": "date"}
    if field not in field_map:
        raise ValueError(f"Неизвестное поле: {field!r}")
    try:
        return lambda b: getattr(b, field_map[field]) == value
    except ValueError:
        return lambda b: getattr(b, field_map[field]) == value


def preview_changes(brews: List[Brew], field: str, value: str) -> List[Dict]:
    """Превью: какие записи попадут под массовое обновление."""
    field_map = {"name": "name", "style": "style", "volume": "volume", "date": "date"}
    if field not in field_map:
        raise ValueError(f"Неизвестное поле: {field!r}")
    target = value
    result = []
    for b in brews:
        if getattr(b, field_map[field]) == target:
            result.append({"name": b.name, "style": b.style, "volume": b.volume, "date": b.date, "field": field, "old": getattr(b, field_map[field]), "new": target})
    return result


def apply_update(brews: List[Brew], field: str, value: str) -> int:
    """Массовое обновление: изменяет поля Brew, удовлетворяющих условию."""
    field_map = {"name": "name", "style": "style", "volume": "volume", "date": "date"}
    if field not in field_map:
        raise ValueError(f"Неизвестное поле: {field!r}")
    target = value
    count = 0
    for b in brews:
        if getattr(b, field_map[field]) == target:
            setattr(b, field_map[field], target)
            count += 1
    return count


def main() -> None:
    brews = [
        Brew("IPA Классик", "IPA", 20.0, "2024-01-10"),
        Brew("Stout Тёмный", "Stout", 15.0, "2024-01-15"),
        Brew("Wheat Светлый", "Wheat", 25.0, "2024-01-20"),
    ]
    print("До обновления:")
    for b in brews:
        print(f"  {b}")
    field, value = "style", "IPA"
    preview = preview_changes(brews, field, value)
    print(f"\nПревью обновления поля {field!r}={value!r}:")
    for row in preview:
        print(f"  {row['name']}: {row['old']} -> {row['new']}")
    updated = apply_update(brews, field, value)
    print(f"\nОбновлено записей: {updated}")
    print("После обновления:")
    for b in brews:
        print(f"  {b}")


if __name__ == "__main__":
    main()
