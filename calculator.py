def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # 故意不處理除以零
    return a / b


if __name__ == "__main__":
    print(add(3, 4))
    print(divide(10, 0))
