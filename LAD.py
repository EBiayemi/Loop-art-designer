print("Star Pymaid")
rows = int(input("Enter the number of rows: "))
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()
print("Floyd's Triangle")
rows = int(input("Enter the number of rows: "))
number = 1
for i in range(1, rows + 1):
    for j in range(i):
        print(number, end=" ")
    print()
print("Number Diamond")
rows = int(input("Enter the number of rows: "))
half_rows = (rows + 1) //2
for i in range(1, half_rows + 1):
    for j in range(half_rows - i):
        print(" ", end= " ")
    for j in range(1, 2 * i):
        print(j, end=" ")
    print()
for i in range(half_rows - 1, 0, -1):
    for j in range(half_rows - i):
        print( " ", end=" ")
    for j in range(1, 2 * i):
        print(j, end=" ")
    print()