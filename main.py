class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Performed operation: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Division by zero is not allowed. Result remains unchanged.")
            return None
        self.result = a / b
        print(f"Performed operation: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        self.result = 0.0
        print("Calculator state cleared. Result reset to 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, calculator : uses=None):
        self.calculator = calculator
        self.calculator : uses = calculator : uses
    def __init__(self):
        self.calculator = Calculator()
        self.running = True
    def start(self) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult():.2f}")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Clear Result")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        if choice == '5':
            self.calculator.clear()
            return
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        result = None
        operator = ""
        if choice == '1':
            result = self.calculator.add(num1, num2)
            operator = "+"
        elif choice == '2':
            result = self.calculator.subtract(num1, num2)
            operator = "-"
        elif choice == '3':
            result = self.calculator.multiply(num1, num2)
            operator = "*"
        elif choice == '4':
            result = self.calculator.divide(num1, num2)
            operator = "/"
        if result is not None:
            pass 
        else:
            pass

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

