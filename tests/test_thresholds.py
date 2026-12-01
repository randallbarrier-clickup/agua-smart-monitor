import pytest

from smart_monitor.thresholds import lead_limit_ppb, should_alert


def test_us_limit():
    assert lead_limit_ppb("US") == 15.0


def test_country_codes_are_case_insensitive():
    assert lead_limit_ppb(" us ") == 15.0


def test_alerts_at_eighty_percent_of_limit():
    assert should_alert("US", 12.0) is True
    assert should_alert("US", 11.9) is False


def test_unsupported_market_raises():
    with pytest.raises(KeyError):
        lead_limit_ppb("ZZ")


def test_negative_reading_rejected():
    with pytest.raises(ValueError):
        should_alert("US", -1)
