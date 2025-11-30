class Calculator:
    def get_number(self, prompt):
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Please enter a valid number.")

    def get_operation(self):
        operations = ['+', '-', '*', '/']
        while True:
            op = input("Choose an operation (+, -, *, /): ").strip()
            if op in operations:
                return op
            print("Invalid operation, try again")

    def calculate(self, a, b, op):
        if op == '+':
            return a + b
        elif op == '-':
            return a - b
        elif op == '*':
            return a * b
        elif op == '/':
            if b == 0:
                print("Error: Division by zero is not allowed")
                return None
            return a / b

    def run(self):
        print("Console Calculator")
        while True:
            a = self.get_number("Enter the first number: ")
            b = self.get_number("Enter the second number: ")
            op = self.get_operation()

            result = self.calculate(a, b, op)
            if result is not None:
                print(f"Result: {result}")

            cont = input("Do you want to continue? (y/n): ").strip().lower()
            if cont != 'y':
                break


if __name__ == "__main__":
    calc = Calculator()
    calc.run()
