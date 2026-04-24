# using def functions for each calculation
def addition(a,b):
    return a+b

def subtraction(a,b):
    return a-b

def  multiplication(a,b):
    return a*b

def  division(a,b):
    return a/b
# main program

def cal():
    print("===calculator===")
    print("1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")

    choice = input("pick a number 1-4:")
    if choice == '1':
        num1=float(input("for addition enter your value:"))
        num2=float(input("enter the value to add with :"))
        total=num1+num2
        print(round(total, 2))
    elif choice == '2':
        num1=float(input("for subtraction enter your value:"))
        num2=float(input("enter the value to subtraction with :"))
        total=num1-num2
        print(round(total, 2))
    elif choice == '3':
        num1=float(input("for multiplication enter your value:"))
        num2=float(input("enter the value to multiply with :"))
        total=num1*num2
        print(round(total, 2))

    elif choice == '4':
        num1=float(input("for division enter your value:"))
        num2=float(input("enter the value to divide with :"))    
    try:
       total=num1/num2
    #    print(round(total,2))
    except ZeroDivisionError:
        print("you can't divide by zero!!")
    
cal()