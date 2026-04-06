# function to add two numbers
def add(a, b):
    return a + b


# function to subtract two numbers
def subtract(a, b):
    return a - b


# function to multiply two numbers
def multiply(a, b):
    return a * b


# function to divide two numbers
def divide(a, b):
    return a / b


# run calculator continuously
while True:

    print("\nSimple CLI Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Choose an option: ")

    # exit program
    if choice == "5":
        print("Calculator closed.")
        break

    # take numbers from user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # perform operations
    if choice == "1":
        print("Result:", add(num1, num2))

    elif choice == "2":
        print("Result:", subtract(num1, num2))

    elif choice == "3":
        print("Result:", multiply(num1, num2))

    elif choice == "4":
        print("Result:", divide(num1, num2))

    else:
        print("Invalid choice.")