"""Basic descriptive statistics helpers."""
from __future__ import annotations

from collections import Counter


def mean(values):
    """Return the arithmetic mean of a non-empty sequence of numbers."""
    if not values:
        raise ValueError("mean requires at least one value")
    return sum(values) / len(values)


def median(values):
    """Return the median of a non-empty sequence of numbers."""
    if not values:
        raise ValueError("median requires at least one value")
    ordered = sorted(values)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2


def mode(values):
    """Return all modes of a non-empty sequence, sorted in ascending order.

    Every value that occurs the maximum number of times is included, so a
    tie yields multiple modes. Raises ValueError for empty input.
    """
    if not values:
        raise ValueError("mode requires at least one value")
    counts = Counter(values)
    highest = max(counts.values())
    return sorted(value for value, count in counts.items() if count == highest)
