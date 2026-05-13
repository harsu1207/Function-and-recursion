# Write a python program using function 
# to convert Celsius to Fahrenheit

def celsius_to_fahrenheit(celsius):
    Fahrenheit = (celsius * 9/5) + 32
    return Fahrenheit
c= float(input("enter your number : "))
f= celsius_to_fahrenheit(c)

print(f"The value is: {f}")




