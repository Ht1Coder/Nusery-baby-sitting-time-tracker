import random
import platform
import os
import string
import re
def go_to_main_menu():
     start = int(input("Press 0 to go to main menu:    "))
     if start == 0:
         main_menu()
         start += 1
     else:
         print("Invalid input please try again ")
         go_to_main_menu()
def clear_screen():
     if platform.system() == "Windows":
           os.system('cls')
     else:
           os.system('clear')
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None
def add_new_parent_and_child():
      print("Added new parent and child")
def add_new_baby_sitter():
      clear_screen()
      print("------------REGISTER BABY SITTER------------")
      first_name = str(input("What is your first name? ")).strip().lower()
      last_name = str(input("What is your last name? ")).strip().lower()    
      password = str(input("What is your password ")).strip()    
      email = str(input("What is your email? "))
      valid_email = is_valid_email(email)
      while valid_email == False:
           print("The email is invalid, try again \n")
           email = str(input("What is your email? "))
           print("type q to quit")
           if email == "q":
                break

def baby_sitting_login():
      print("Opened up login menu")
def baby_sitting_logout():
      print("Opened up logout menu")
def show_all_baby_sitters():
      print("Showing all baby sitters")
def show_all_families():
      print("Showing all families")
def active_baby_sitters():
      print("Showing Active_baby_sitters ")
def exit_to_main_menu():
      print("Exit to main menu ")
def generate_5_number_code_otp():
      otp_code_character_choice = string.ascii_letters + string.digits + string.punctuation   
      otp_code = "".join(random.choice(otp_code_character_choice)for _ in range (5))
      return otp_code

def main_menu():
     clear_screen()
     print("Pick one of your options below: ")
     print("1) Add a New baby sitter ")
     print("2) Add a new parent and child ") 
     print("3) Baby sitting login ")
     print("4) Baby sitting logout ")
     print("5) Show all baby sitters ")
     print("6) Show all families ")
     print("7) Active babysitters ")
     print("8) Exit to main menu ")    
     choice = int(input("Type which a number corresponding to your choice 1-8: "))
     
     if choice == 1:
          clear_screen()
          add_new_baby_sitter() 
          go_to_main_menu()
     elif choice == 2:
          clear_screen()
          add_new_parent_and_child()
          go_to_main_menu()
     elif choice == 3:
          clear_screen()
          baby_sitting_login()
          go_to_main_menu()
     elif choice == 4:
          clear_screen()
          baby_sitting_logout()
          go_to_main_menu()
     elif choice == 5:
          clear_screen()
          show_all_baby_sitters()
          go_to_main_menu()
     elif choice == 6:
          clear_screen()
          show_all_families()
          go_to_main_menu()
     elif choice == 7:
          clear_screen()
          active_baby_sitters()
          go_to_main_menu()
     elif choice == 8:
          clear_screen()
          exit_to_main_menu()
          go_to_main_menu()
     else: 
           clear_screen()
           print("Invalid charcter please pick one of the choices")
           go_to_main_menu()
          

print("Welcome to the Nusery!")
print("This app helps tracking baby sitting time and caculates payments ")
start = int(input("Press 0 to start:    "))
if start == 0:
     main_menu()
     start += 1
else:
     print("Invalid input please try again ")


    