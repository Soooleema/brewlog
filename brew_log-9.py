# === Stage 9: Поиск по нескольким словам ===
# Project: BrewLog
def parse_search_query(text):
    """
    Разбирает строку поиска в набор включающих и исключающих слов.
    Искать совпадения по словам (case-insensitive), префикс '-' означает исключение.
    """
    query = text.strip()
    if not query:
        return None, []

    tokens = query.split()
    include_terms = []
    exclude_terms = []

    for token in tokens:
        if token.startswith('-'):
            exclude_terms.append(token[1:].strip().lower())
        else:
            include_terms.append(token.lower())

    if not include_terms and not exclude_terms:
        return None, []

    return include_terms, exclude_terms


def matches_terms(brew, include_terms, exclude_terms):
    """
    Проверяет, что строка из полей записи совпадает с включающими словами
    и не содержит исключающих слов.
    """
    haystack = []
    for field in ('name', 'style', 'volume', 'date'):
        value = getattr(brew, field, '')
        if value:
            haystack.append(str(value).lower())

    for term in include_terms:
        if not any(term in item for item in haystack):
            return False

    for term in exclude_terms:
        if any(term in item for item in haystack):
            return False

    return True


def search_brews(brews, query):
    """
    Возвращает список варок, подходящих под поисковый запрос.
    """
    include_terms, exclude_terms = parse_search_query(query)
    if not include_terms and not exclude_terms:
        return list(brews)

    results = []
    for brew in brews:
        if matches_terms(brew, include_terms, exclude_terms):
            results.append(brew)

    return results
