"""Regional lead (Pb) limits used by Smart Monitor firmware alerts."""
from __future__ import annotations

import json
from pathlib import Path

_REGIONS_FILE = Path(__file__).with_name("regions.json")

# Agua warns customers at 80% of the local limit, before water is non-compliant.
EARLY_WARNING_PCT = 80


def load_regions() -> dict:
    """Every certified market, keyed by ISO 3166-1 alpha-2 code."""
    with _REGIONS_FILE.open(encoding="utf-8") as fh:
        return json.load(fh)


def lead_limit_ppb(country_code: str) -> float:
    """Lead limit in ppb (equivalent to µg/L) for one market."""
    regions = load_regions()
    code = country_code.strip().upper()
    if code not in regions:
        raise KeyError(f"Smart Monitor is not certified for market '{code}'")
    return float(regions[code]["lead_ppb"])


def should_alert(country_code: str, reading_ppb: float) -> bool:
    """True when a reading reaches the early-warning share of the local limit."""
    if reading_ppb < 0:
        raise ValueError("reading_ppb cannot be negative")
    return reading_ppb * 100 >= lead_limit_ppb(country_code) * EARLY_WARNING_PCT
