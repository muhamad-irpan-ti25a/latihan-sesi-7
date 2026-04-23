for i in range(5):
    for x in range(5):
        if i == 3 or x == 2:
            print("*", end=" ")
        else:
            print("-", end=" ")

    print()


for b in range(5):
    for c in range(5):
        if b == 0 or b == 4 or c == 0 or c == 4:
            print("*", end=" ")
        else:
            print("-", end=" ")

    print()


    

for i in range(1, 6):
    for x in range(1, i+1):
        print("*", end=" ")
    print()

for i in range(5, 0, -1):
    for x in range(1, i+1):
        print("*", end=" ")
    print()

n = 5

for i in range(1, n+1):
    for j in range(n - i):
        print(" ", end=" ")
    for  k in range(2*i-1):
        print("*", end=" ")
    print()

for i in range(n-1, 0, -1):
    for j in range(n - i):
        print(" ", end=" ")
    for k in range(2*i-1):
        print("*", end=" ")
    print()

n = 9
for i in range(n):
    for x in range(n):
        if i == x or i+x ==n-1:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()

for i in range(5):
    for x in range(5):
        if i == 0 or i == 4 or x == 0 or x == 4:
            print("*", end=" ")
        elif i == 2 and x == 2:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print()

n = 4

for i in range(n):
    for x in range(n+2):
        if (i+x) % 4 == 0:
            print("*", end=" ")
        elif i % 2 == 0 and x % 4 == 2:
            print("*", end=" ")
        else:
            print("-", end =" ")
    print()