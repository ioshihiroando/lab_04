class Stack:
    """Стек, в котором последний добавленный элемент извлекается первым."""
    def __init__(self):
        self._items = []

    def push(self, item) -> None:
        """Добавить элементы на вершину стека."""
        self._items.append(item)

    def pop(self):
        """Удалить и вернуть последний добавленный элемент. Если стек пуст, вызвать IndexError"""
        return self._items.pop()

    def peek(self):
        """Вернуть последний добавленный элемент без удаления из стека. Если стек пуст, вызвать IndexError"""
        return self._items[-1]

    def __len__(self) -> int:
        """Вернуть количество элементов в стеке."""
        return len(self._items)

