import random

random_number =random.randint(1,100)
while True:
     guess=float(input("This is a random number guessing game. Pick a random number from 1-100: "))
     if guess == random_number:
         print("Correct! you won")
         break
     elif guess > 100:
         print("Number exceeds range try again")
     elif guess > random_number:
         print("Too high")
         print("Try again")
     elif guess < random_number:
         print("Too low")
         print("Try again")
     else:
         print("Somthing went wrong")