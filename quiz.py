
print("================================")
print("       PYTHON QUIZ GAME")
print("================================")

score = 0

print("\n1. What is Python?")
print("a) Programming Language")
print("b) Operating System")
print("c) Web Browser")

answer = input("Enter your answer: ")

if answer.lower() == "a":
    print("Correct Answer!")
    score += 1
else:
    print("Wrong Answer! Correct answer is a")

print("\n2. Which function is used to display output?")
print("a) input()")
print("b) print()")
print("c) type()")

answer = input("Enter your answer: ")

if answer.lower() == "b":
    print("Correct Answer!")
    score += 1
else:
    print("Wrong Answer! Correct answer is b")

print("\n3. Which symbol is used for comments?")
print("a) //")
print("b) #")
print("c) @")

answer = input("Enter your answer: ")

if answer.lower() == "b":
    print("Correct Answer!")
    score += 1
else:
    print("Wrong Answer! Correct answer is b")

print("\n4. Which data type stores True or False?")
print("a) int")
print("b) str")
print("c) bool")

answer = input("Enter your answer: ")

if answer.lower() == "c":
    print("Correct Answer!")
    score += 1
else:
    print("Wrong Answer! Correct answer is c")

print("\n5. Which loop is used to iterate over a sequence?")
print("a) for")
print("b) if")
print("c) break")

answer = input("Enter your answer: ")

if answer.lower() == "a":
    print("Correct Answer!")
    score += 1
else:
    print("Wrong Answer! Correct answer is a")

print("\n================================")
print("          QUIZ RESULT")
print("================================")

print("Your Score:", score, "/5")

if score == 5:
    print("Excellent! Perfect Score!")
elif score >= 3:
    print("Good Job! Keep Practicing!")
else:
    print("Keep Learning! Try Again!")

print("Thank you for playing!")
