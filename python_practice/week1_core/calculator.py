def safe_calculator():
    print("=== Safe Input Calculator ===")
    print("Enter two numbers and an operator (+, -, *, /) to calculate.")
    print("Type 'exit' as the first number to quit.\n")

    while True:
        user_input = input("Enter first number (or 'exit'): ").strip()
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break

        try:
            # Try parsing the first number
            num1 = float(user_input)

            # Prompt for and parse the operator
            operator = input("Enter operator (+, -, *, /): ").strip()
            if operator not in ['+', '-', '*', '/']:
                print("Invalid operator! Please use +, -, *, or /.")
                continue

            # Prompt for and parse the second number
            num2 = float(input("Enter second number: ").strip())

            # Perform computation
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                result = num1 / num2

        except ValueError:
            print("Error: Invalid input! Please make sure to enter numeric values.")
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed!")
        else:
            # Runs only if no exceptions were raised in the try block
            print(f"Success! Result: {num1} {operator} {num2} = {result}")
        finally:
            # This block runs at the end of every loop iteration regardless of success or error
            print("--- Iteration Complete ---\n")

# Run the calculator
safe_calculator()