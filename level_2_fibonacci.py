# ask the user how many Fibonacci numbers to generate
terms = int(input("Enter number of terms: "))

# first two Fibonacci numbers
first = 0
second = 1

print("Fibonacci sequence:")

# generate sequence
for i in range(terms):

    # print current number
    print(first, end=" ")

    # update numbers
    first, second = second, first + second