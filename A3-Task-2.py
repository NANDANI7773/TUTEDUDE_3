import math 

def square_root(num):
    return math.sqrt(num)

def logarithm (num):
    return math.log(num)

def sine(num):
    return math.sin(num)

number = float(input("Enter a number : "))
print(f"Square root : {square_root(number)}")
print(f"Logarithm : {logarithm(number)}")
print(f"Sine : {sine(number)}")
