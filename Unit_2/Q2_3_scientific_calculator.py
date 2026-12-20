# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 2
# Question Number: 2.3

import math

history = []


class NegativeSqrtError(Exception):
    pass


def calculate(choice, first, second=None):
    if choice == "1":
        return first + second
    elif choice == "2":
        return first - second
    elif choice == "3":
        return first * second
    elif choice == "4":
        return first / second
    elif choice == "5":
        return first ** second
    elif choice == "6":
        if first < 0:
            raise NegativeSqrtError("Square root of a negative number is not allowed.")
        return math.sqrt(first)
    elif choice == "7":
        return math.log(first)
    elif choice == "8":
        return math.sin(math.radians(first))
    elif choice == "9":
        return math.cos(math.radians(first))
    else:
        raise ValueError("Invalid operation selected.")


while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1.Add  2.Subtract  3.Multiply  4.Divide  5.Power")
    print("6.Square root  7.Natural log  8.Sin  9.Cos  0.Exit")

    choice = input("Enter choice: ")
    if choice == "0":
        print("Calculator closed.")
        break

    try:
        first = float(input("Enter first number: "))
        second = None

        if choice in ["1", "2", "3", "4", "5"]:
            second = float(input("Enter second number: "))

        result = calculate(choice, first, second)

    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    except Exception as error:
        print("Unexpected error:", error)
    else:
        print("Result:", result)
        history.append((choice, first, second, result))
    finally:
        print("Audit status: Calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
