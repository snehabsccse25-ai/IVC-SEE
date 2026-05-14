def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    try:
        number = int(input("Enter a non-negative integer: "))
        print(f"{number}! = {factorial(number)}")
    except ValueError as error:
        print(f"Invalid input: {error}")
