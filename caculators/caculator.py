print("This is a basic caculator give an operator and 2 number and I will solve it.")
operator = input("Enter operator:")
number1 = float(input("Enter the first number:"))
number2 = float(input("Enter the second number:"))
if operator == "+":
    result = number1 + number2
elif operator == "-":
    result = number1 - number2
elif operator == "*":
    result = number1 * number2
elif operator == "/":
    result =  number1 / number2
else:
    print("I think you typed somthing wrong or I dont have the operator")
print(result)
