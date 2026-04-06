# ask the user to enter a number
number = int(input("Enter a number: "))

# prime numbers must be greater than 1
if number > 1:

    # check every number from 2 up to number-1
    for i in range(2, number):

        # if number is divisible, it is not prime
        if number % i == 0:
            print("The number is not prime.")
            break

    # if loop finishes without finding a divisor
    else:
        print("The number is prime.")

# numbers less than or equal to 1 are not prime
else:
    print("The number is not prime.")