while True:
    print("\n=== Simple Calculator ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "5":
        print("Goodbye!")
        break

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    if choice == "1":
        answer = num1 + num2
        print("Answer:", answer)

    elif choice == "2":
        answer = num1 - num2
        print("Answer:", answer)

    elif choice == "3":
        answer = num1 * num2
        print("Answer:", answer)

    elif choice == "4":
        if num2 != 0:
            answer = num1 / num2
            print("Answer:", answer)
        else:
            print("Error: Division by zero is not allowed.")

    else:
        print("Invalid option. Please choose 1-5.")