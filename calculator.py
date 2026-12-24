def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("除數不可為 0")
    return a / b


if __name__ == "__main__":
    print(add(3, 4))
    try:
        print(divide(10, 0))
    except ValueError as e:
        print(f"錯誤：{e}")
