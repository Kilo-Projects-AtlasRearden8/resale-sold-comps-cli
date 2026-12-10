"""Price math for resale comparable sales.

Pure functions with no dependencies so they are easy to test offline.
"""

from __future__ import annotations

from statistics import mean, median
from typing import Iterable


def price_list(prices: Iterable[float]) -> list[float]:
    """Return a sorted list of prices as floats."""
    return sorted(float(p) for p in prices)


def count(prices: Iterable[float]) -> int:
    """Number of recorded prices."""
    return len(price_list(prices))


def minimum(prices: Iterable[float]) -> float | None:
    """Lowest price, or None when there are no prices."""
    prices = price_list(prices)
    return prices[0] if prices else None


def maximum(prices: Iterable[float]) -> float | None:
    """Highest price, or None when there are no prices."""
    prices = price_list(prices)
    return prices[-1] if prices else None


def average(prices: Iterable[float]) -> float | None:
    """Mean price, or None when there are no prices."""
    prices = price_list(prices)
    return mean(prices) if prices else None


def median_price(prices: Iterable[float]) -> float | None:
    """Median price, or None when there are no prices."""
    prices = price_list(prices)
    return median(prices) if prices else None


def stats(prices: Iterable[float]) -> dict[str, float | int | None]:
    """All summary statistics for a list of prices."""
    prices = price_list(prices)
    return {
        "count": len(prices),
        "min": minimum(prices),
        "max": maximum(prices),
        "average": average(prices),
        "median": median_price(prices),
    }
