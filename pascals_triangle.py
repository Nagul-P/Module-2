from math import factorial

rows = int(input("Enter the number of rows: "))

for n in range(rows):
    # Print leading spaces to shape the triangle
    print(" " * (rows - n), end="")

    # Compute and print C(n, k) = n! / (k! * (n - k)!)
    for k in range(n + 1):
        value = factorial(n) // (factorial(k) * factorial(n - k))
        print(value, end=" ")

    print()
