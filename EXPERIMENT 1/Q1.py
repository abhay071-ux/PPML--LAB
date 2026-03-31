num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))
operator = input("Enter the operator: ")

if operator == "+":
    print("Addition is:", num1 + num2)

elif operator == "-":
    print("Subtraction is:", num1 - num2)

elif operator == "*":
    print("Multiplication is:", num1 * num2)

elif operator == "/":
    print("Division is:", num1 / num2)

elif operator == "//":
    print("Floor Division:", num1 // num2)

elif operator == "%":
    print("Modulus:", num1 % num2)

elif operator == "**":
    print("Exponential:", num1 ** num2)

else:
    print("Invalid operator")

                      
                  
             
            
