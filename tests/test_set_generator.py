import pytest

from src.set_generator import (
    generate_almost_sorted_set,
    generate_random_set,
    generate_reverse_set,
    generate_set_with_duplicates,
    generate_sorted_set,
)


def test_random_set_has_requested_size_and_integer_elements():
    result = generate_random_set(100, seed=312)

    assert len(result) == 100
    assert all(type(item) is int for item in result)


def test_random_set_is_reproducible():
    assert generate_random_set(100, seed=312) == generate_random_set(100, seed=312)


def test_sorted_set_is_ascending():
    assert generate_sorted_set(5) == [0, 1, 2, 3, 4]


def test_reverse_set_is_descending():
    assert generate_reverse_set(5) == [4, 3, 2, 1, 0]


def test_almost_sorted_set_preserves_elements_and_has_few_inversions():
    original = list(range(10))
    result = generate_almost_sorted_set(10, seed=312)
    inversions = sum(
        left > right
        for index, left in enumerate(result)
        for right in result[index + 1:]
    )

    assert sorted(result) == original
    assert 1 <= inversions <= 3


def test_almost_sorted_set_with_one_or_two_elements():
    assert generate_almost_sorted_set(1, seed=312) == [0]
    assert generate_almost_sorted_set(2, seed=312) == [1, 0]


def test_almost_sorted_set_is_reproducible():
    first = generate_almost_sorted_set(20, seed=312)
    second = generate_almost_sorted_set(20, seed=312)

    assert first == second


def test_set_with_duplicates_has_many_repeated_values():
    result = generate_set_with_duplicates(100, seed=312)

    assert len(result) == 100
    assert len(set(result)) <= 20


def test_set_with_duplicates_is_reproducible():
    first = generate_set_with_duplicates(100, seed=312)
    second = generate_set_with_duplicates(100, seed=312)

    assert first == second


def test_generators_handle_zero_size():
    assert generate_random_set(0, seed=312) == []
    assert generate_sorted_set(0) == []
    assert generate_reverse_set(0) == []
    assert generate_almost_sorted_set(0, seed=312) == []
    assert generate_set_with_duplicates(0, seed=312) == []


def test_generators_reject_invalid_sizes():
    generators = (
        generate_random_set,
        generate_sorted_set,
        generate_reverse_set,
        generate_almost_sorted_set,
        generate_set_with_duplicates,
    )

    for generate in generators:
        with pytest.raises(ValueError):
            generate(-1)
        with pytest.raises(TypeError):
            generate(1.5)
