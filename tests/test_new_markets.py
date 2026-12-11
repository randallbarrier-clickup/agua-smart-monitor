import pytest

from smart_monitor.thresholds import lead_limit_ppb, load_regions, should_alert


@pytest.mark.parametrize(
    "code, limit",
    [("CA", 5.0), ("GB", 10.0), ("DE", 10.0), ("FR", 10.0), ("ES", 10.0)],
)
def test_new_market_limits(code, limit):
    assert lead_limit_ppb(code) == limit


def test_canada_warns_earlier_than_us():
    assert should_alert("CA", 4.0) is True
    assert should_alert("US", 4.0) is False


def test_eu_markets_warn_at_eight_ppb():
    for code in ("DE", "FR", "ES", "GB"):
        assert should_alert(code, 8.0) is True
        assert should_alert(code, 7.9) is False


def test_all_ten_markets_certified():
    assert len(load_regions()) == 10
