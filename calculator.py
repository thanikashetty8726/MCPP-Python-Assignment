def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "Cannot divide by zero"
    return a/b
while True:
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    choice=input("Enter your choice: ")
    if choice=="5":
        print("Thank you for using the calculator. Bye!")
        break
    if choice in["1","2","3","4"]:
        a=float(input("Enter first number:"))
        b=float(input("Enter second number:"))
        if choice=="1":
            print(f"Addition={add(a,b)}")
        elif choice=="2":
            print(f"Subtraction={subtract(a,b)}")
        elif choice=="3":
            print(f"Multiplication={multiply(a,b)}")
        elif choice=="4":
            print(f"Division={divide(a,b)}")
    else:
        print(f" Invalid choice" )

