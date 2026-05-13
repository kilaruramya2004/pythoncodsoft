def get_number(Message):
    while True:
        try:
            return float(input(Message))
        except ValueError:
            print("Invalid input — please enter a number.")

def choose_operation():
    print("\nChoose operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    return input("Enter choice (1/2/3/4): ")

def calculate(n1, n2, choice):
    if choice == '1':
        return n1 + n2
    if choice == '2':
        return n1 - n2
    if choice == '3':
        return n1 * n2
    if choice == '4':
        if n2 == 0:
            return "Error: Division by zero."
        return n1 / n2
    return "Error: Invalid operation choice."

def main():
    print("Simple Calculator")
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")
    choice = choose_operation()
    result = calculate(num1, num2, choice)
    print("\nResult:", result)

if __name__ == "__main__":
    main()