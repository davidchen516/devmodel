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


def test_median_even():
    assert stats.median([1, 2, 3, 4]) == 2.5


def test_median_even_two_elements_returns_float():
    result = stats.median([1, 3])
    assert result == 2.0
    assert isinstance(result, float)


def test_median_even_unsorted():
    assert stats.median([4, 2, 1, 3]) == 2.5


def test_median_empty_raises():
    with pytest.raises(ValueError):
        stats.median([])
