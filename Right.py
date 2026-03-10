rows = int(input("Enter the number of rows: "))

i = 1

while i <= rows:
    spaces = rows - i
    stars = 1

    # print spaces
    while spaces > 0:
        print(" ", end="")
        spaces -= 1

    # print stars
    while stars <= i:
        print("*", end="")
        stars += 1

    print()
    i += 1