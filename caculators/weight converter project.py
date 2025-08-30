consent = input(
    ("This is a converter from kg to pounds and visa versa do you want to participate? yes/no  "))
if consent == "yes":
    weight = float(input("How much do you weigh? "))
    unit = input("lbs or kg: ")
    if unit == "lbs":
        print("Your weight in kg is:", weight * 0.45359237)
    elif unit == "kg":
        print("Your weight in lbs is:", weight * 2.20462262)
    else:
        print("Pick lbs or kg")
elif consent == "no":
    print("Ok but if you ever want to consent say yes next time")
else:
    print("Try again")
