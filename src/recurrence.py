def gcd_iterative(a: int, b: int) -> int:
    if not (type(a) == int and type(b) == int):
        raise TypeError("Функция принимает только переменные типа int")
    a, b = sorted([abs(a), abs(b)], reverse=True)
    if b == 0:
        return a
    while a % b != 0:
        r = a % b
        a, b = b, r
    return b


def gcd_recursive(a: int, b: int) -> int:
    if not (type(a) == int and type(b) == int):
        raise TypeError("Функция принимает только переменные типа int")
    a, b = sorted([abs(a), abs(b)], reverse=True)
    if b == 0:
        return a
    if a % b != 0:
        return gcd_recursive(b, a % b)
    return b
