# Quiz Game

questions = ("What's my favorite song?: ",
              "How many elements are in the periodic table?: ",
              "What is my favorite game?: ",
              "How many bones are in the human body:",
              "Favorite Color?: ")

options = (("A. Die Hard", "B. I Know", "C. Overdue", "D. What's the Use?"),
           ("A. 116", "B. 117", "C. 118", "D. 119"),
           ("A. God of War Ragnarok", "B. Super Mario Galaxy", "C. Black Myth Wukong", "D. Hollow Knight"),
           ("A. 206", "B. 207", "C. 208", "D. 209"),
           ("A. Red", "B. White", "C. Black", "D. Blue"))

answers = ("A", "D", "A", "A","A")
guesses =[]
score = 0
question_num = 0

for question in questions:
    print("----------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, or D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT! ")
    else:
        print("INCORRECT!: ")
        print(f"{answers[question_num]} is the correct answer")

    question_num += 1

print("----------------------")
print("        REUSLTS       ")
print("----------------------")

print("answers: ", end=" ")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end=" ")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f" Your Score is {score}%")