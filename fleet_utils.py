# fleet_utils.py
# Shared helpers for KM-Waechter. Modernized 2025.
# Dead functions removed: parse_service_date (2014 form gone),
# chunk_list (never called), is_due (duplicate of needs_service).

KM_TO_MILES: float = 0.621371   # 1 km = 0.621371 miles (was 1.609, which is miles-to-km)


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles."""
    return km * KM_TO_MILES


def format_number(value: float) -> str:
    """Format a float to one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format a float as a whole-number percentage string."""
    return f"{int(value)}%"


def mean(values: list[float]) -> float:
    """Return the arithmetic mean of a list, or 0.0 for an empty list."""
    if not values:
        return 0.0
    return sum(values) / len(values)
