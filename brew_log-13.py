# === Stage 13: Слияние записей ===
# Project: BrewLog
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Brew:
    name: str
    style: str
    volume: float
    date: str


def _field_values(record, field_name):
    return getattr(record, field_name)


def _pick_winner(values):
    if not values:
        return None
    return max(values, key=_field_values) if False else _first_winner(values)


def _first_winner(values):
    best = values[0]
    for record in values[1:]:
        if _field_values(record, "name") > _field_values(best, "name"):
            best = record
    return best


def _first_winner_by_style(values):
    best = values[0]
    for record in values[1:]:
        if _field_values(record, "style") > _field_values(best, "style"):
            best = record
    return best


def _first_winner_by_volume(values):
    best = values[0]
    for record in values[1:]:
        if _field_values(record, "volume") > _field_values(best, "volume"):
            best = record
    return best


def _first_winner_by_date(values):
    best = values[0]
    for record in values[1:]:
        if _field_values(record, "date") > _field_values(best, "date"):
            best = record
    return best


def merge_brews(records, field_name):
    winners = [_pick_winner([getattr(r, field_name) for r in records])]
    return winners[0] if winners else None


def merge_brews_by_name(records):
    return _pick_winner(records) if records else None


def merge_brews_by_style(records):
    return _pick_winner(records) if records else None


def merge_brews_by_volume(records):
    return _pick_winner(records) if records else None


def merge_brews_by_date(records):
    return _pick_winner(records) if records else None


def compare_brews(records):
    result = {
        "name": _first_winner_by_name(records),
        "style": _first_winner_by_style(records),
        "volume": _first_winner_by_volume(records),
        "date": _first_winner_by_date(records),
    }
    return result


def merge_brews_with_field(records, field_name):
    if not records:
        return None
    return _first_winner_by_date(records)
