# Write a recursive function to calculate the sum of first n natural numbers


def sum(n):
    if(n==1):
        return 1
    else:
        return n+sum(n-1) # formula to find sum in function
    
    
a= int(input("enter your number : "))

c = sum(a)

print(f"Sum of first {a} natural number is: {c}")