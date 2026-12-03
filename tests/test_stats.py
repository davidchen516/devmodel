import pytest

from devmodel import stats


def test_mean_basic():
    assert stats.mean([1, 2, 3]) == 2


def test_mean_empty_raises():
    with pytest.raises(ValueError):
        stats.mean([])


def test_median_odd():
    assert stats.median([3, 1, 2]) == 2


def test_median_single():
    assert stats.median([5]) == 5
