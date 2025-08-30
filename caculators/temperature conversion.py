print("This is a Celsuis/Fahrenheit temperature convertor!")
temp = float(input("What is the temperature?"))
unit = input("Celsuis or Fahrenheit(C/F)?")
unit = unit.lower()
if unit == "c":
    answer = ((temp * 1.8) + 32)
elif unit == "f":
    answer = ((temp - 32) * (5/9))
else:
    print("Try again somthing went wrong")
print(f"This is {answer} degress C")