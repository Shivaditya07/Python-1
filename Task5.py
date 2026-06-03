# Diamond Pattern with Alphabets.
n = int(input("Enter the number of rows: "))
for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end = " ")
    for k in range(2 * i - 2, -1, -1):
        print(chr(65 + k), end = " ")
    print()