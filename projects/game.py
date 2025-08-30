def ask_question(question, correct_answers, level, points, lives):
    answer = input(question + " ").lower()
    if answer in correct_answers:
        points += 1
        print(f"Correct! You now have {points} points. Level {level} complete.")
    else:
        lives -= 1
        print(f"Incorrect. You have {lives} lives left.")
    return points, lives

def play_quiz(level, points, lives):
    questions = [
        ("What does AI stand for?", ["artificial intelligence"]),
        ("What is the full name for RAM?", ["random access memory"]),
        ("Who created the bombe?", ["alan turing"]),
        ("What bus sends data?", ["data bus"]),
        ("What is ROM?", ["read only memory"]),
        ("What is the register that holds the address of the instruction?", ["mar", "memory address register"]),
        ("What register holds the current instruction?", ["cir", "current instruction register"]),
        ("What is the name of the bus that sends addresses?", ["address bus"]),
        ("What is the full name of the CU?", ["control unit"]),
        ("What is the result of binary 0101?", ["5"])
    ]

    for q, correct in questions:
        level += 1
        points, lives = ask_question(q, correct, level, points, lives)
    return points, lives

def tutorial(level, lives):
    print("This is the tutorial!")
    print("You will be asked 3 questions to see how it works.")

    tutorial_qs = [
        ("How many numbers are there in an 8-bit binary?", ["255"]),
        ("What is the full name for the ALU?", ["arithmetic logic unit"]),
        ("What does CPU stand for?", ["central processing unit"])
    ]

    for q, correct in tutorial_qs:
        level += 1
        _, lives = ask_question(q, correct, level, 0, lives)

    return level, lives

def main():
    lives = 3
    points = 0
    level = 0

    username = input("What is your username? ")
    print(f"Hello {username}, welcome to the quiz game! You have 3 lives. Get 10 points to win!")

    start_tutorial = input("Do you want a tutorial? Y/N ").lower()
    if start_tutorial == "y" or start_tutorial == "yes":
        level, lives = tutorial(level, lives)

    elif start_tutorial == "n" or start_tutorial == "no":
        print("Skipping tutorial...")

    else:
        print("Invalid choice, skipping tutorial by default.")

    start_game = input("Do you understand how to play now? Y/N ").lower()
    if start_game == "n" or start_game == "no":
        print("Restarting tutorial...")
        level, lives = tutorial(level, lives)

    print("Starting the game now!")
    points, lives = play_quiz(level, points, lives)

    print(f"Game over! You finished with {points} points and {lives} lives.")
    print("Thank you for playing!")

main()
