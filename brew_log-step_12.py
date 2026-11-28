# === Stage 12: Быстрые фильтры ===
# Project: BrewLog
from datetime import date, timedelta

def get_today_brews(brews):
    today = date.today()
    result = []
    for brew in brews:
        brew_date = date.fromisoformat(brew["date"])
        if brew_date == today:
            result.append(brew)
    return result

def get_weekly_brews(brews):
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    result = []
    for brew in brews:
        brew_date = date.fromisoformat(brew["date"])
        if week_start <= brew_date <= week_end:
            result.append(brew)
    return result

def get_overdue_brews(brews):
    today = date.today()
    result = []
    for brew in brews:
        brew_date = date.fromisoformat(brew["date"])
        if brew_date < today:
            result.append(brew)
    return result
