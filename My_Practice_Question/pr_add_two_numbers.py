#adding 2 numbers alredy defined in the code.
# num_1=10 #python automatically identifies the data type of the variable and assigns it to the variable.
# num_2=20 
# sum=num_1+num_2 #adding the two numbers
# print("sum of 2 Mumbers=",sum)

'''
Take 2 numbers as input from the user and add them.
'''
num_1=int(input("Enter the first number=")) #input() function takes input from the user and returns it as a string. We need to convert it to an integer using int() function.
num_2=int(input("Enter the Second Number=")) #input() function takes input from the user and returns it as a string. We need to convert it to an integer using int() function.
result=num_1 + num_2 #adding the two numbers
print("Sum of 2 numbers=", result)