# Calculator - a simple console program
# Operations: +, -, *, /
# The history of calculations is saved in the file history.txt

FILE_NAME = "history.txt"


class Operation:
    # parent class for all operations
    def __init__(self, symbol):
        self.symbol = symbol

    def apply(self, a, b):
        # every child class writes its own version of this method
        return 0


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
    # 5.0 -> "5", 2.5 -> "2.5"
    if number == int(number):
        return str(int(number))
    return str(number)


class Calculator:
    def __init__(self):
        self.operations = [Addition(), Subtraction(), Multiplication(), Division()]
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
        record = show_number(a) + " " + symbol + " " + show_number(b) + " = " + show_number(result)
        self.save_record(record)
        return result

    def save_record(self, record):
        # "a" = append: the file is created if it does not exist
        file = open(FILE_NAME, "a", encoding="utf-8")
        file.write(record + "\n")
        file.close()

    def read_history(self):
        # return the list of lines from the file
        lines = []
        try:
            file = open(FILE_NAME, "r", encoding="utf-8")
        except FileNotFoundError:
            return lines
        for line in file:
            line = line.strip()
            if line != "":
                lines.append(line)
        file.close()
        return lines

    def remove_last_record(self):
        lines = self.read_history()
        if len(lines) == 0:
            return False
        file = open(FILE_NAME, "w", encoding="utf-8")
        for line in lines[:-1]:
            file.write(line + "\n")
        file.close()
        return True

    def clear_history(self):
        # without the os module the file can not be deleted,
        # so we make it empty instead
        try:
            file = open(FILE_NAME, "r", encoding="utf-8")
            file.close()
        except FileNotFoundError:
            return False
        file = open(FILE_NAME, "w", encoding="utf-8")
        file.close()
        return True


def read_number(question):
    while True:
        text = input(question).strip().replace(",", ".")
        try:
            number = float(text)
        except ValueError:
            print("Invalid number, please try again.")
            continue
        # reject nan and inf
        if number != number or number == float("inf") or number == float("-inf"):
            print("Number is not valid, please try again.")
            continue
        return number


def calculate_menu(calculator):
    if calculator.last_result is not None:
        answer = input("Use previous result (" + show_number(calculator.last_result)
                       + ") as first number? (y/n): ").strip().lower()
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
        print("Result: " + show_number(result))
    except ValueError as error:
        print("Error: " + str(error))


def history_menu(calculator):
    lines = calculator.read_history()
    if len(lines) == 0:
        print("History is empty.")
        return
    number = 1
    for line in lines:
        print(str(number) + ". " + line)
        number = number + 1


def main():
    calculator = Calculator()
    try:
        while True:
            print()
            print("===== CALCULATOR =====")
            print("1. Calculate")
            print("2. Show history")
            print("3. Remove last history record")
            print("4. Clear history file")
            print("0. Exit")
            choice = input("Choice: ").strip()
            if choice == "1":
                calculate_menu(calculator)
            elif choice == "2":
                history_menu(calculator)
            elif choice == "3":
                if calculator.remove_last_record():
                    print("Removed.")
                else:
                    print("Nothing to remove.")
            elif choice == "4":
                if calculator.clear_history():
                    print("History cleared.")
                else:
                    print("No file found.")
            elif choice == "0":
                break
            else:
                print("Invalid choice.")
    except (KeyboardInterrupt, EOFError):
        print()
    print("Goodbye!")


main()
