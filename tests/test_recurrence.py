import pytest

from src.recurrence import gcd_iterative, gcd_recursive


def test_gcd_with_positive_numbers():
    assert gcd_iterative(48, 18) == 6
    assert gcd_recursive(48, 18) == 6
    assert gcd_iterative(18, 48) == 6
    assert gcd_recursive(18, 48) == 6
    assert gcd_iterative(7, 5) == 1
    assert gcd_recursive(7, 5) == 1


def test_gcd_with_zero():
    assert gcd_iterative(5, 0) == 5
    assert gcd_recursive(5, 0) == 5
    assert gcd_iterative(0, 5) == 5
    assert gcd_recursive(0, 5) == 5
    assert gcd_iterative(0, 0) == 0
    assert gcd_recursive(0, 0) == 0


def test_gcd_with_negative_numbers():
    assert gcd_iterative(-48, 18) == 6
    assert gcd_recursive(-48, 18) == 6
    assert gcd_iterative(48, -18) == 6
    assert gcd_recursive(48, -18) == 6
    assert gcd_iterative(-48, -18) == 6
    assert gcd_recursive(-48, -18) == 6


def test_gcd_iterative_rejects_invalid_types():
    with pytest.raises(TypeError):
        gcd_iterative("48", 18)
    with pytest.raises(TypeError):
        gcd_iterative(48, 18.0)
    with pytest.raises(TypeError):
        gcd_iterative(True, 18)


def test_gcd_recursive_rejects_invalid_types():
    with pytest.raises(TypeError):
        gcd_recursive("48", 18)
    with pytest.raises(TypeError):
        gcd_recursive(48, 18.0)
    with pytest.raises(TypeError):
        gcd_recursive(True, 18)
