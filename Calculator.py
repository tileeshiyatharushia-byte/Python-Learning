# Basic Calculator Program

num1 = float(input("Enter first number: ")) #input first num
num2 = float(input("Enter second number: ")) #input second num
operator = input("Enter an operator (+, -, *, /): ") #input operator

if operator == "+": #addition
    result = num1 + num2
    print("Result:", result)

elif operator == "-": #subtraction
    result = num1 - num2
    print("Result:", result)

elif operator == "*": #multiplication
    result = num1 * num2
    print("Result:", result)

elif operator == "/": #division
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Error! Division by zero is not allowed.")

else:
    print("Invalid operator!")