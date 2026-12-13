import pytest

from src.sorting import insertion_sort, merge_sort


def test_insertion_sort_empty_list():
    items = []
    result = insertion_sort(items)

    assert result == []
    assert result is not items


def test_insertion_sort_single_element():
    assert insertion_sort([7]) == [7]


def test_insertion_sort_sorted_list():
    assert insertion_sort([1, 2, 3]) == [1, 2, 3]


def test_insertion_sort_reverse_order():
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]


def test_insertion_sort_duplicates():
    assert insertion_sort([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_insertion_sort_negative_numbers():
    assert insertion_sort([-1, 0, -3]) == [-3, -1, 0]


def test_insertion_sort_returns_new_list_without_changing_input():
    items = [3, 1, 2]
    original = items.copy()

    result = insertion_sort(items)

    assert items == original
    assert result is not items


def test_insertion_sort_rejects_non_integer_element():
    with pytest.raises(TypeError):
        insertion_sort(["3"])


def test_insertion_sort_rejects_non_list_argument():
    with pytest.raises(TypeError):
        insertion_sort((2, 1))


def test_merge_sort_empty_list():
    items = []
    result = merge_sort(items)

    assert result == []
    assert result is not items


def test_merge_sort_single_element():
    items = [7]
    result = merge_sort(items)

    assert result == [7]
    assert result is not items


def test_merge_sort_sorted_list():
    assert merge_sort([1, 2, 3]) == [1, 2, 3]


def test_merge_sort_reverse_order():
    assert merge_sort([3, 2, 1]) == [1, 2, 3]


def test_merge_sort_duplicates():
    assert merge_sort([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_merge_sort_negative_numbers():
    assert merge_sort([-1, 0, -3]) == [-3, -1, 0]


def test_merge_sort_returns_new_list_without_changing_input():
    items = [3, 1, 2]
    original = items.copy()

    result = merge_sort(items)

    assert items == original
    assert result is not items


def test_merge_sort_rejects_non_integer_element():
    with pytest.raises(TypeError):
        merge_sort(["3"])
    with pytest.raises(TypeError):
        merge_sort([2, 1.5])


def test_merge_sort_rejects_non_list_argument():
    with pytest.raises(TypeError):
        merge_sort((2, 1))
