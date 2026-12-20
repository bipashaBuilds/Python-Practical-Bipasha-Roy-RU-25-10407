# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 2
# Question Number: 2.2

operation_count = 0


def factorial(number):
    global operation_count
    operation_count += 1
    if number <= 1:
        return 1
    return number * factorial(number - 1)


def fibonacci(number):
    global operation_count
    operation_count += 1
    if number <= 1:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


def recursive_sum(numbers):
    global operation_count
    operation_count += 1
    if len(numbers) == 0:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


def recursive_binary_search(numbers, target, low, high):
    global operation_count
    operation_count += 1
    if low > high:
        return -1

    middle = (low + high) // 2
    if numbers[middle] == target:
        return middle
    if target < numbers[middle]:
        return recursive_binary_search(numbers, target, low, middle - 1)
    return recursive_binary_search(numbers, target, middle + 1, high)


def greet(name="Student", message="Welcome"):
    return message + ", " + name


def show_details(name, course):
    print("Name:", name)
    print("Course:", course)


def main():
    global operation_count

    while True:
        print("\n1. Fibonacci")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Function arguments and scope")
        print("6. Lambda, filter and map pipeline")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            n = int(input("Enter number of terms: "))
            if n < 0:
                print("Enter a non-negative number.")
            else:
                print("Fibonacci:", [fibonacci(i) for i in range(n)])

        elif choice == "2":
            n = int(input("Enter a non-negative number: "))
            if n < 0:
                print("Negative number is not allowed.")
            else:
                print("Factorial:", factorial(n))

        elif choice == "3":
            numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
            print("Sum:", recursive_sum(numbers))

        elif choice == "4":
            numbers = sorted(list(map(int, input("Enter numbers separated by spaces: ").split())))
            target = int(input("Enter number to search: "))
            position = recursive_binary_search(numbers, target, 0, len(numbers) - 1)
            print("Sorted list:", numbers)
            print("Position:", position)

        elif choice == "5":
            print(greet())
            print(greet(name="Bipasha", message="Hello"))
            show_details(course="CSE AI/ML", name="Bipasha")
            print("Global operation count:", operation_count)

        elif choice == "6":
            numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
            clean_numbers = list(filter(lambda x: x >= 0, numbers))
            even_numbers = list(filter(lambda x: x % 2 == 0, clean_numbers))
            squared_values = list(map(lambda x: x * x, even_numbers))
            discounted_values = list(map(lambda x: round(x * 0.90, 2), even_numbers))
            print("After removing negative numbers:", clean_numbers)
            print("Even numbers:", even_numbers)
            print("Squared values:", squared_values)
            print("Values after 10% discount:", discounted_values)

        elif choice == "0":
            print("Program ended.")
            break
        else:
            print("Invalid choice. Try again.")

    print("Total function operations:", operation_count)


main()
