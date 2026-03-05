def sum(a,b):
    print("The sum of a and b is",a+b)
def sub(a,b):
    print("The difference of a and b is",a-b)
def multiply(a,b):
    print("The product of a and b is",a*b)
def divide(a,b):
    print("The division of a and b is",a/b)


choice=input("Enter 'a' if you want addition. Enter 'b' if you subtraction.Enter 'c' if you want to multiply and enter 'd' if you want to divide ")
a=int(input("Enter first number"))
b=int(input("enter seocnd number"))
if choice=="a":
    sum(a,b)
elif choice=="b":
    sub(a,b)
elif choice=="c":
    multiply(a,b)
elif choice=="d":
    divide(a,b)
else:
    print("invalid input")    
    

     

   
   


