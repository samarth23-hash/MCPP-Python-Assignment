
# main.py

import mymath

while True:
    print("\n--- MY MATH MODULE ---")
    print("1. Factorial")
    print("2. Check Prime")
    print("3. Reverse Number")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 4:
        print("Exiting...")
        break

    if choice in [1, 2, 3]:
        n = int(input("Enter a number: "))

        if choice == 1:
            print("Factorial:", mymath.factorial(n))

        elif choice == 2:
            if mymath.is_prime(n):
                print("It is a Prime Number")
            else:
                print("It is not a Prime Number")

        elif choice == 3:
            print("Reverse Number:", mymath.reverse_number(n))

    else:
        print("Invalid Choice!")
