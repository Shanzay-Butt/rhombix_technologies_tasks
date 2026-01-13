# ***************** Fibonacci generator **********************
# The Fibonacci series is a sequence where each number is the sum of the two preceding numbers,
defined by a mathematical recurrence relationship.

def fibonacci(n):
    a, b = 0, 1    # Initialize first two Fibonacci numbers

    for _ in range(n):
        yield a    # Yield the current Fibonacci number

        # Update values for next Fibonacci number
        # New 'a' becomes old 'b'
        # New 'b' becomes sum of previous 'a' and 'b'
        a, b = b, a + b

# Take input from user 
n = int(input("Enter number of terms: "))

# Call generator function and print Fibonacci series
for num in fibonacci(n):
    print(num, end=" ")


# ********************* OUTPUT **************************
#Enter number of terms: 10
# 0 1 1 2 3 5 8 13 21 34 
