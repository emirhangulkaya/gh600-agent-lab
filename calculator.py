import math


def parse_finite_float(value: str) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("Sayi sonlu olmalidir.")
    return number


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Sifira bolme yapilamaz.")
    return a / b


if __name__ == "__main__":
    try:
        first = parse_finite_float(input("Ilk sayi: "))
        operator = input("Islem (+, - veya /): ").strip()
        second = parse_finite_float(input("Ikinci sayi: "))

        if operator == "+":
            print(add(first, second))
        elif operator == "-":
            print(subtract(first, second))
        elif operator == "/":
            print(divide(first, second))
        else:
            print("Gecersiz islem.")
    except ValueError:
        print("Gecersiz sayi.")
    except ZeroDivisionError as error:
        print(error)
