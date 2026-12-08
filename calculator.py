class Operation:
    def __init__(self, symbol):
        self.symbol = symbol

    def apply(self, a, b):
        raise NotImplementedError


class Addition(Operation):
    def __init__(self):
        super().__init__("+")

    def apply(self, a, b):
        return a + b


class Subtraction(Operation):
    def __init__(self):
        super().__init__("-")

    def apply(self, a, b):
        return a - b


class Multiplication(Operation):
    def __init__(self):
        super().__init__("*")

    def apply(self, a, b):
        return a * b


class Division(Operation):
    def __init__(self):
        super().__init__("/")

    def apply(self, a, b):
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        return a / b


def show_number(number):
    # Display 5.0 as 5
    if number == int(number):
        return str(int(number))
    return str(number)


class Calculator:
    def __init__(self):
        self.operations = [
            Addition(),
            Subtraction(),
            Multiplication(),
            Division()
        ]
        self.last_result = None

    def find_operation(self, symbol):
        for operation in self.operations:
            if operation.symbol == symbol:
                return operation
        return None

    def calculate(self, a, b, symbol):
        operation = self.find_operation(symbol)

        if operation is None:
            raise ValueError("Unknown operation. Use +, -, * or /.")

        result = operation.apply(a, b)
        self.last_result = result
        return result


def read_number(question):
    while True:
        text = input(question).strip().replace(",", ".")

        try:
            number = float(text)
        except ValueError:
            print("Invalid number. Please try again.")
            continue

        # Reject NaN and infinity
        if number != number or number == float("inf") or number == float("-inf"):
            print("Invalid number. Please try again.")
            continue

        return number


def calculate_menu(calculator):
    if calculator.last_result is not None:
        answer = input(
            "Use the previous result ("
            + show_number(calculator.last_result)
            + ") as the first number? (y/n): "
        ).strip().lower()

        if answer == "y":
            a = calculator.last_result
        else:
            a = read_number("First number: ")
    else:
        a = read_number("First number: ")

    b = read_number("Second number: ")
    symbol = input("Operation (+, -, *, /): ").strip()

    try:
        result = calculator.calculate(a, b, symbol)
        print("Result:", show_number(result))
    except ValueError as error:
        print("Error:", error)


def main():
    calculator = Calculator()

    try:
        while True:
            print()
            print("===== CALCULATOR =====")
            print("1. Calculate")
            print("0. Exit")

            choice = input("Choice: ").strip()

            if choice == "1":
                calculate_menu(calculator)
            elif choice == "0":
                break
            else:
                print("Invalid choice.")

    except (KeyboardInterrupt, EOFError):
        print()

    print("Goodbye!")


main()
