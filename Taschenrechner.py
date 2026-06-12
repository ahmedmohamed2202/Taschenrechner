number1= float(input("Enter Nmber:"))
Operator= input("")
number2= float(input("Enter Nmber:"))

if Operator == "+":
    print(number1+number2)
elif Operator == "-":
    print(number1-number2)
elif Operator == "^":
    print(number1**number2)
elif Operator == "/":
    if number2==0:
        print("Error:Division by zero is not allowed!")
    else: print(number1/number2)    
elif Operator == "*":
    print(number1*number2)
else: print("Error: Invalid Operator")    