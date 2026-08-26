# test_km_wachter.py
from km_wachter import needs_service, wear_percent, WARN_AT_PERCENT


def test_wear_percent_uses_true_division():
    # 14,900 of 15,000 km = 99.333...% — must NOT be floored to 0.
    result = wear_percent(14900, 15000)
    assert 99.0 < result < 100.0, f"Expected ~99.3%, got {result}"


def test_warn_at_percent_is_80():
    # The threshold must remain exactly 80 — do not change this constant.
    assert WARN_AT_PERCENT == 80


def test_almost_due_car_is_flagged():
    # A car at 14,900 of its 15,000 km window is about 99% worn and MUST be flagged.
    assert needs_service({"id": "VOS-4471", "odometer": 14900, "last_service_km": 0}) is True


def test_missing_reading_is_not_treated_as_zero():
    # A car with NO last-service reading must not be treated as fully worn.
    assert needs_service({"id": "VOS-7788", "odometer": 92000}) is False
