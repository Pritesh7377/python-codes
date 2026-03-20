num=int(input("Eenter a number to cont the how many digits are there:"))
count=0
while num >0:
    num=num//10
    count +=1
print(count)