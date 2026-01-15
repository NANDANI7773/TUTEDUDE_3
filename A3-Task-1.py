
def factorial (number):
    
    if number == 1 :
        return 1
    else:
        return number*factorial(number-1)
        
    
num= int(input("Enter a number: "))
print(f"Factorial of {num} is : {factorial(num)}")


    




