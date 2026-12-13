from random import Random


def generate_random_set(size: int, seed: int | None = None) -> list[int]:
    if type(size) != int:
        raise TypeError("Значение size функции должно быть целым неотрицательным числом.")
    if size < 0:
        raise ValueError("Значение size функции должно быть целым неотрицательным числом.")
    result = []
    r = Random(seed)
    for i in range(size):
        result.append(r.randint(-100_000, 100_000))
    return result


def generate_sorted_set(size: int) -> list[int]:
    if type(size) != int:
        raise TypeError("Значение size функции должно быть целым неотрицательным числом.")
    if size < 0:
        raise ValueError("Значение size функции должно быть целым неотрицательным числом.")
    return list(range(size))


def generate_reverse_set(size: int) -> list[int]:
    if type(size) != int:
        raise TypeError("Значение size функции должно быть целым неотрицательным числом.")
    if size < 0:
        raise ValueError("Значение size функции должно быть целым неотрицательным числом.")
    return list(range(size-1, -1, -1))


def generate_almost_sorted_set(size: int, seed: int | None = None) -> list[int]:
    if type(size) != int:
        raise TypeError("Значение size функции должно быть целым неотрицательным числом.")
    if size < 0:
        raise ValueError("Значение size функции должно быть целым неотрицательным числом.")
    result = list(range(size))
    if 0 <= size <= 1:
        return result
    r = Random(seed)
    reverses = [(i, i+1) for i in range(0, size-1, 2)]
    for i in range(3):
        if len(reverses) == 0:
            break
        random_reverse = reverses.pop(r.randint(0, len(reverses)-1))
        result[random_reverse[0]], result[random_reverse[1]] = (
            result[random_reverse[1]], result[random_reverse[0]])
    return result


def generate_set_with_duplicates(size: int, seed: int | None = None) -> list[int]:
    if type(size) != int:
        raise TypeError("Значение size функции должно быть целым неотрицательным числом.")
    if size < 0:
        raise ValueError("Значение size функции должно быть целым неотрицательным числом.")
    result = []
    if 0 <= size <= 1:
        return list(range(size))
    r = Random(seed)
    while size > 0:
        if size <= 2:
            duplicate = r.randint(-5, 10)
            for _ in range(size):
                result.insert(r.randint(0, len(result)), duplicate)
            break
        cnt_duplicates = r.randint(2, min(size, 5))
        size -= cnt_duplicates
        duplicate = r.randint(-5, 10)
        for _ in range(cnt_duplicates):
            result.insert(r.randint(0, len(result)), duplicate)
    return result

