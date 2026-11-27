# === Stage 11: Постраничный вывод ===
# Project: BrewLog
from dataclasses import dataclass


@dataclass
class Page:
    page: int
    page_size: int


@dataclass
class Brew:
    title: str
    style: str
    volume: float
    date: str


def paginate_brews(brews: list[Brew], page: int, page_size: int) -> list[Brew]:
    if page_size <= 0:
        raise ValueError("Размер страницы должен быть положительным")
    if page < 1:
        raise ValueError("Номер страницы должен быть не меньше 1")
    total = len(brews)
    start = (page - 1) * page_size
    end = start + page_size
    return brews[start:end]


def total_pages(brews: list[Brew], page_size: int) -> int:
    if page_size <= 0:
        raise ValueError("Размер страницы должен быть положительным")
    total = len(brews)
    if total == 0:
        return 0
    return (total + page_size - 1) // page_size


def is_last_page(brews: list[Brew], page: int, page_size: int) -> bool:
    total = len(brews)
    start = (page - 1) * page_size
    return start >= total
