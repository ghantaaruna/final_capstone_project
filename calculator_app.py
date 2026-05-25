class Calculator:
    """
    Simple calculator application.
    """

    def add(self, a: int, b: int) -> int:
        return a + b

    def subtract(self, a: int, b: int) -> int:
        return a - b

    def multiply(self, a: int, b: int) -> int:
        return a * b

    def divide(self, a: int, b: int):

        if b == 0:
            return "Division by zero is not allowed"

        return a / b


if __name__ == "__main__":

    calc = Calculator()

    print("Addition:", calc.add(10, 5))

    print("Subtraction:", calc.subtract(10, 5))

    print("Multiplication:", calc.multiply(10, 5))

    print("Division:", calc.divide(10, 5))
