def insertion_sort(items: list[int]) -> list[int]:
    """
    Возвращает новый список целых чисел, отсортированный по возрастанию методом вставок.
    Исходный список не изменяется.

    Вызывает TypeError, если аргумент не список или содержит элемент, тип которого отличается от int.
    """
    if type(items) != list:
        raise TypeError("Функция принимает только список переменных типа int")
    result = []
    index = 1
    if len(items) == 0:
        return result
    if type(items[0]) != int:
        raise TypeError("Функция принимает только список переменных типа int")
    result.append(items[0])
    while index < len(items):
        if type(items[index]) != int:
            raise TypeError("Функция принимает только список переменных типа int")
        i = 0
        while i < len(result) and items[index] > result[i]:
            i += 1
        result.insert(i, items[index])
        index += 1
    return result


def merge_sort(items: list[int]) -> list[int]:
    """
    Возвращает новый список целых чисел, отсортированный по возрастанию методом слияния.
    Исходный список не изменяется.

    Вызывает TypeError, если аргумент не список или содержит элемент, тип которого отличается от int.
    """
    if type(items) != list:
        raise TypeError("Функция принимает только список переменных типа int")
    if len(items) == 0:
        return []
    if len(items) == 1:
        if type(items[0]) == int:
            return items.copy()
        raise TypeError("Функция принимает только список переменных типа int")
    left = merge_sort(items[:len(items) // 2])
    right = merge_sort(items[len(items) // 2:])

    result = []
    left_index, right_index = 0, 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append((right[right_index]))
            right_index += 1
    if left_index >= len(left):
        result.extend(right[right_index:])
    else:
        result.extend(left[left_index:])
    return result

