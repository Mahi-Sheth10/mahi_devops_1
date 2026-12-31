def main():
    print("===== SIMPLE CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")

    try:
        choice = int(input("Enter your choice: "))
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except EOFError:
        print("No input provided")
        return
    except ValueError:
        print("Invalid input")
        return

    if choice == 1:
        print("Result:", num1 + num2)
    elif choice == 2:
        print("Result:", num1 - num2)
    elif choice == 3:
        print("Result:", num1 * num2)
    elif choice == 4:
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")
    elif choice == 5:
        print("Result:", num1 % num2)        
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()