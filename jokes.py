def calculate(first_number, operator, second_number):
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number === 0:
            raise ValueError("Cannot divide by zero.")
        return first_number / second_number
    raise ValueError("Please use one of these operators: +, -, *, /")


def main():
    print("Simple Calculator")
    print("Enter 0 0 + to exit.")

    while True:
        try:
            first_text, second_text, operator = input(
                "Enter first number, second number, and operator (for example: 10 5 +): "
            ).split()
            first_number = float(first_text)
            second_number = float(second_text)

            if first_number == 0 and second_number == 0 and operator == "+":
                print("Goodbye!")
                break

            result = calculate(first_number, operator, second_number)
            print(f"Result: {result}")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
