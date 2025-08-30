questions = ("What is the full name of the MAR?: ", "What does the ALU stand for?: ",
             "What is the result of the binary 0101?: ", " What is the full name for MDR?: ", "What is the full name of the CU?: ")
options = (("A. Memory Accumalative register", "B. Main Arthmetic register", "C. Memory Adress Register", "D. Main Automatic Register"), ("A. Arthmetic Linear Unit", "B. Arthmetic Logic Unit", "C. Accumalative Linear Unit", "D. Accumalative Logic Unit"),
           ("A. 100", "B. 1010", "C.25", "D.5"), ("A. Memory Data Register", "B. Main Data Register", "C. Memory Driver Register", "D. Main Driver Register"), ("A. Command Unit ", "B. Control unifier ", "C. Control Unit", "D. Commmand Unifier"))
answers = ("C", "B", "D", "A", "C")
guesses = []
score = 0
question_num = 0
for question in questions:
    print("---------------------------")
    print(question)
    for option in options[question_num]:
         print(option)

    guess = input("Enter (A, B, C, D): ").upper
    guesses.append(guess)
    if guess == answers[question_num]:
         score += 1
         print("Correct!")
    else: 
         print("Incorrect!")
         print(f"{answers[question_num]} is the correct answer")
    question_num += 1
print("---------------------------")
print("          Score            ")
print("---------------------------") 
score = int(score / (question_num + 1))
print(f"Your score is {score}%")