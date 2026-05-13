#Write a python function which converts inches to cms

def inches_to_cms(n):
    cms = n*2.54
    return cms


a = int(input("Enter your value: "))
c= inches_to_cms(a)

print(f"The converson of {a} into cms is : {c}")
