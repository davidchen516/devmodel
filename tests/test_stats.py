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


def test_mode_single_mode():
    assert stats.mode([1, 2, 2, 3]) == [2]


def test_mode_tie_returns_all_modes_sorted():
    assert stats.mode([1, 1, 2, 2, 3]) == [1, 2]


def test_mode_tie_unsorted_input_still_ascending():
    assert stats.mode([2, 3, 1, 2, 1]) == [1, 2]


def test_mode_all_unique_returns_all_sorted():
    assert stats.mode([3, 1, 2]) == [1, 2, 3]


def test_mode_single_element():
    assert stats.mode([5]) == [5]


def test_mode_all_identical():
    assert stats.mode([7, 7, 7]) == [7]


def test_mode_floats():
    assert stats.mode([1.5, 2.5, 1.5]) == [1.5]


def test_mode_empty_raises():
    with pytest.raises(ValueError):
        stats.mode([])
