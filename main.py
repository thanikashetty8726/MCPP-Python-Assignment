import mymath
while True:
    print("1.Factorial")
    print("2.Check prime number")
    print("3.Reverse number")
    print("4.Exit")
    choice=input("Enter your choice: ")
    if choice=="4":
        print(f"Program ended")
        break
    if choice in["1","2","3","4"]:
        n=int(input("Enter a number:"))
        if choice=="1":
            print(f"Factorial={mymath.factorial(n)}" )
        elif choice=="2":
            if mymath.is_prime(n):
                print(f"{n} is a prime number")
            else:
                print(f"{n} is not a prime number")
        elif choice=="3":
            print(f"Reverse number={mymath.reverse_number(n)}" )
    else:
        print(f"Invalid choice")
