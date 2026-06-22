def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        return "Cannot divide by zero"
    return a/b


while True:
    print("\n --- Simple Calculator ---")

    print("1.   +")
    print("2.   -")
    print("3.   *")
    print("4.   /")
    print("\n5.   Exit")

    choice = input("\n Choose an option (1-5):")
    if choice == "5":
        print("Thank you for using the calculator!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice! Please enter 1 to 5")
        continue

    try:
        num1 = int(input("Enter first number:"))
        num2 = int(input("Enter second number:"))

        if choice == "1":
            result = add(num1, num2)
            print(f"\n{num1} + {num2} =  {result}")
        elif choice == "2":
            result = subtract(num1, num2)
            print(f"\n{num1} - {num2} =  {result}")
        elif choice == "3":
            result = multiply(num1, num2)
            print(f"\n{num1} * {num2} =  {result}")
        elif choice == "4":
            result = divide(num1, num2)
            print(f"\n{num1} / {num2} =  {result}")


    except ValueError:
        print("Please enter valid numbers")