import pytest

from src.data_structure import Stack


def test_stack_pops_last_added_item_first():
    stack = Stack()
    stack.push("first")
    stack.push("second")

    assert stack.pop() == "second"
    assert stack.pop() == "first"


def test_stack_peek_does_not_remove_item():
    stack = Stack()
    stack.push(312)

    assert stack.peek() == 312
    assert len(stack) == 1
    assert stack.pop() == 312


def test_stack_length_changes_after_push_and_pop():
    stack = Stack()
    assert len(stack) == 0

    stack.push(312)
    assert len(stack) == 1

    stack.pop()
    assert len(stack) == 0


def test_stack_bool_depends_on_length():
    stack = Stack()
    assert bool(stack) is False

    stack.push(0)
    assert bool(stack) is True

    stack.pop()
    assert bool(stack) is False


def test_stack_pop_raises_index_error_when_empty():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()


def test_stack_peek_raises_index_error_when_empty():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.peek()
