x = int(input("Give me your grade? "))
if x >= 0 and x <= 40:
     print("Your grade is D")
elif x >= 40 and x <= 50:
     print("Your grade is C")
elif x >= 50 and x <= 80:
     print("Your grade is B")
elif x >= 80 and x <= 100:
     print("Your grade is A")
else:
     print("Your grade is invalid")