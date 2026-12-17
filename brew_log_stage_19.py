# === Stage 19: Серии по дням ===
# Project: BrewLog
from collections import OrderedDict


def group_consecutive_days(actions):
    """Группирует действия по «варка» в серии подряд идущих дней.

    actions: итерируемый объект кортежей (date, brew_id, action).
    Возвращает список списков групп, где внутри каждой группы
    действия отсортированы по дате. Дни считаются подряд, если
    между соседними датами ровно один календарный день.
    """
    ordered = OrderedDict()
    for date, brew_id, action in actions:
        ordered[date] = ordered.get(date, set())
        ordered[date].add((brew_id, action))

    sorted_dates = sorted(ordered.keys())
    groups = []
    current_group = []
    previous_date = None

    for date in sorted_dates:
        if previous_date is not None and (date - previous_date).days == 1:
            current_group.append(ordered[date])
        else:
            if current_group:
                groups.append(current_group)
            current_group = [ordered[date]]
        previous_date = date

    if current_group:
        groups.append(current_group)

    return groups


def group_consecutive_days_by_brew(actions):
    """Группирует действия по «варка» в серии с учётом brew_id.

    Действия группируются только если они относятся к одной и той же
    «варке» и их даты образуют непрерывную последовательность.
    Возвращает список списков групп.
    """
    ordered = OrderedDict()
    for date, brew_id, action in actions:
        ordered[date] = ordered.get(date, set())
        ordered[date].add((brew_id, action))

    sorted_dates = sorted(ordered.keys())
    groups = []
    current_group = []
    previous_date = None
    current_brew_id = None

    for date in sorted_dates:
        same_brew = all(brew_id == current_brew_id for _, brew_id, _ in
                        ordered[date])
        if previous_date is not None and same_brew and \
                (date - previous_date).days == 1:
            current_group.append(ordered[date])
        else:
            if current_group:
                groups.append(current_group)
            current_group = [ordered[date]]
            current_brew_id = ordered[date][0][1]
        previous_date = date

    if current_group:
        groups.append(current_group)

    return groups


def series_summary(groups):
    """Формирует краткое описание каждой серии действий.

    groups: список групп из group_consecutive_days.
    Возвращает список кортежей (start_date, end_date, count).
    """
    summary = []
    for group in groups:
        dates = [date for date in sorted(group.keys())]
        summary.append((dates[0], dates[-1], len(dates)))
    return summary
