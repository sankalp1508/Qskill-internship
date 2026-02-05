import numpy as np

print("Welcome to Matrix Operations Tool 😊")

while True:

    print("\nChoose what you want to do:")
    print("1. Add two matrices")
    print("2. Subtract two matrices")
    print("3. Multiply two matrices")
    print("4. Find transpose of a matrix")
    print("5. Find determinant of a matrix")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # ADDITION OF TWO MATRIX
    if choice == "1":

        print("\nLet's enter first matrix (Matrix A)")
        r1 = int(input("How many rows? "))
        c1 = int(input("How many columns? "))

        A = []
        for i in range(r1):
            print("Enter values for row", i+1, ":")
            A.append(list(map(int, input().split())))

        print("\nNow enter second matrix (Matrix B)")
        r2 = int(input("How many rows? "))
        c2 = int(input("How many columns? "))

        B = []
        for i in range(r2):
            print("Enter values for row", i+1, ":")
            B.append(list(map(int, input().split())))

        A = np.array(A)
        B = np.array(B)

        print("\nHere is the result:")
        print(A + B)

    #  SUBTRACTION  OF TWO MATRIX
    elif choice == "2":

        print("\nLet's enter first matrix (Matrix A)")
        r1 = int(input("How many rows? "))
        c1 = int(input("How many columns? "))

        A = []
        for i in range(r1):
            print("Enter values for row", i+1, ":")
            A.append(list(map(int, input().split())))

        print("\nNow enter second matrix (Matrix B)")
        r2 = int(input("How many rows? "))
        c2 = int(input("How many columns? "))

        B = []
        for i in range(r2):
            print("Enter values for row", i+1, ":")
            B.append(list(map(int, input().split())))

        A = np.array(A)
        B = np.array(B)

        print("\nHere is the result:")
        print(A - B)

    # MULTIPLICATION  OF TWO MATRIX
    elif choice == "3":

        print("\nLet's enter first matrix (Matrix A)")
        r1 = int(input("How many rows? "))
        c1 = int(input("How many columns? "))

        A = []
        for i in range(r1):
            print("Enter values for row", i+1, ":")
            A.append(list(map(int, input().split())))

        print("\nNow enter second matrix (Matrix B)")
        r2 = int(input("How many rows? "))
        c2 = int(input("How many columns? "))

        B = []
        for i in range(r2):
            print("Enter values for row", i+1, ":")
            B.append(list(map(int, input().split())))

        A = np.array(A)
        B = np.array(B)

        print("\nHere is the result:")
        print(np.dot(A, B))

    # TRANSPOSE  OF TWO MATRIX
    elif choice == "4":

        print("\nLet's enter your matrix")
        r = int(input("How many rows? "))
        c = int(input("How many columns? "))

        A = []
        for i in range(r):
            print("Enter values for row", i+1, ":")
            A.append(list(map(int, input().split())))

        A = np.array(A)

        print("\nTranspose of the matrix:")
        print(A.T)

    # DETERMINANT  OF TWO MATRIX
    elif choice == "5":

        n = int(input("\nEnter size of square matrix: "))

        A = []
        for i in range(n):
            print("Enter values for row", i+1, ":")
            A.append(list(map(int, input().split())))

        A = np.array(A)
        

        print("\nDeterminant of the matrix:")
        print(np.linalg.det(A))

    #  EXIT
    elif choice == "6":
        print("\nThanks for using the Matrix Tool 👋")
        break

    else:
        print("\nOops! Please enter a valid option.")
