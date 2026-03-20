num_1 = int(input("Enter first number: "))
num_2 = int(input("Enter second number: "))
num_3 = int(input("Enter third number: "))

if num_1>num_2 and num_1>num_3:
    print(f"{num_1} is bigger")
elif num_2 > num_3:
    print(f"{num_2} is bigger")
else:
    print(f"{num_3} is bigger")
    
    #Batter way using bilt in method
    
num_1 = int(input("Enter first number: "))
num_2 = int(input("Enter second number: "))
num_3 = int(input("Enter third number: "))

largest = max(num_1, num_2, num_3)
print(f"{largest} is the biggest")