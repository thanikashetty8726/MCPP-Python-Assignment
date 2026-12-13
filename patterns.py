#patterns.py-Multiplication tables 1 to 10 using a nested loop
print(" MULTIPLICATION TABLE 1 to 10 " )
for i in range (1,11):
    for j in range(1,11):
        print(f"{i*j:4}", end=" ")
    print()
        
