# Write a Python program to create a calculator using functions.


def add(a,b):
    return a + b

def substract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    return a / b

num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))

print("1.Add")
print("2.subtract")
print("3.multiply")
print("4.divide")

choice = int(input("enter choice:"))

if choice == 1:
    print("result:",add(num1 ,num2))

elif choice == 2:
    print("result:",subtract(num1 ,num2))

elif choice ==3:
    print("result:",multiply(num1 ,num2))

elif choice ==4:
    if num2!=0:
    print("result:",divide(num1 , num2))
    else:
    print(" can not be divide by 0 ")

else:
    print("invalid choice")
