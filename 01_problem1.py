# Write a program using functions to find greatest of three numbers.

def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b 
    elif(c>a and c>b):
        return c
a = int(input("Enter your number 1: "))
b = int(input("Enter your number 2: "))
c = int(input("Enter your number 3: "))  

f = greatest(a,b,c)
print(f"Gretaest number is : {greatest(a,b,c)}")
