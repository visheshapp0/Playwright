def addTwoNum(num1,num2):
    print(num1+num2)

def subTwoNum(num1,num2):
    print(num1-num2)

def mulTwoNum(num1,num2):
    print(num1*num2)

def divTwoNum(num1, num2):
    try:
        print(num1/num2)
    except ZeroDivisionError:
        print("Divison by Zero not Allowed")
print("--------Calculator----------")
modFlag = 0
flag = 0
while(flag!=1):
    
    print("\nChoose what arithmetic operation you want to perfrom from 1-4")
    print("\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")
    choice = input("Enter the option number : \n")
    

    if choice.isdigit():
        print("Great")
    else:
        print("Choose the right option from the menu based on 1-4")
        continue
    if int(choice) >5 or int(choice)==0:
        print("Choose option wisely")
        continue
    try:
        num1 = float(input("Enter the 1st Number\n"))
        num2 = float(input("Enter the 2nd Number\n"))
    except ValueError:
        print("Invalid Input")
        continue

    print("------Result------")
    

    if float(choice) == 1:
        addTwoNum(num1,num2)
    elif float(choice) ==2:
        subTwoNum(num1,num2)
    elif float(choice) == 3:
        mulTwoNum(num1,num2)
    elif float(choice) == 4:
        divTwoNum(num1,num2)
    print("\n\nIf you want continue the press 0 else press 1:\n"); 
   
    try:
        modFlag = int(input())
    except ValueError:
        print("Invalid Input\nChoose Again...")
        

    if modFlag == 1:
        flag=1
        print("Thankyou for using the calculator")


        